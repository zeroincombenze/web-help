# -*- coding: utf-8 -*-
#
# Copyright 2026 Zeroincombenze srls <https://www.zeroincombenze.it>
#
# License LGPL-3.0-or-later (https://www.gnu.org/licenses/lgpl).
#
"""Context help RST engine: pure docutils, no Odoo import, Python 2.7 and 3.

Help sources live in ``<module>/help/``: ``common/`` plus one directory per
group of Odoo versions (``v10``, ``v11_14``, ``v15``, ``v16_20``). A file in
the group directory overrides the file with the same name in ``common/``.
Italian twins carry the iso code before the extension (``page.it_IT.rst``).

Custom directives::

    .. help-page:: name                 page key becomes <module>.<name>
       :title: Title
       :model: res.partner
       :view: base.view_partner_form, base.view_partner_tree
       :view-type: form
       :when: move_type != entry       see when_match()
       :priority: 96                    1 the highest; 96 when missing

    .. help-include:: file.rst          group dir, then common/ fallback

    .. help-inherit:: module.name       change a page of another module
       :section: label                  section id or name
       :position: after                 before | after | replace | remove

       RST content

    .. help-question:: Question?        FAQ entry, content is the answer
    .. help-question::                  :auto: questions from fields help
       :auto:
       :model: res.partner

    .. help-version:: >=17              content kept only on matching versions

       RST content (sections allowed)

    .. help-if:: module = sale          content kept only when the modules /
                                        models condition is met, see
       RST content (sections allowed)   installed_match()

    .. help-tour:: name                 guided tour, run in the Odoo tab by
       :label: Show me how              web_context_help_tour; shown as a
                                        button only when that module is
       .. help-step:: field:name        installed. Targets: field:<name>,
          :click:                       button:<name>, tab:<page name>,
          :position: bottom             menu:<xmlid>, css:<selector>, new,
                                        save, discard, search, filters,
          RST text of the step          actions, breadcrumb, statusbar.
                                        :click: Next clicks the target.

    .. help-video:: /module/static/description/demo.mp4
       :alt: Title of the video         tooltip and accessible name
       :width: 100%                     max width; 960px when missing

       Same player the page editor inserts; the file is in the static
       directory of a module, like the image directive.

Roles: :field:`name` (highlight field in Odoo tab), :tour:`name` (run tour),
:version:`16|text;17-18|text;*|text` (text of the first matching version).

Buttons: [`Save`] is shown as a button, the label inside a frame
(<span class="wch-button">); tabs: [``Notes``] is shown as a tab, the label
inside a frame without bottom line (<span class="wch-tab">); see
button_frames().

Version conditions: ``16``, ``16-18``, ``>=17``, ``>17``, ``<=16``, ``<17``,
``*`` (any), several joined by comma (``10,16``). The version is the major
of the running Odoo; when unknown, the lowest version of the group is used.
"""
from __future__ import unicode_literals

import hashlib
import io
import logging
import os
import re
import sys

from docutils import core, io as docio, nodes
from docutils.parsers.rst import Directive, directives, roles
from docutils.readers.doctree import Reader as DoctreeReader
from markupsafe import escape

_logger = logging.getLogger(__name__)

VERSION_GROUPS = (
    (10, 10, "v10"),
    (11, 14, "v11_14"),
    (15, 15, "v15"),
    (16, 20, "v16_20"),
)
COMMON = "common"
DEFAULT_LANG = "en_US"
POSITIONS = ("before", "after", "replace", "remove")
RE_LANG = re.compile(r"^(?P<base>.+?)\.(?P<lang>[a-z]{2}_[A-Z]{2})\.rst$")
RE_VERSION_CMP = re.compile(r"^(>=|<=|>|<)\s*(\d+)$")
RE_VERSION_RANGE = re.compile(r"^(\d+)(?:\s*-\s*(\d+))?$")


def group_version(group):
    """Lowest Odoo major of a group: ``v16_20`` -> 16"""
    for lo, _dummy, name in VERSION_GROUPS:
        if name == group:
            return lo
    return VERSION_GROUPS[-1][0]


def version_match(spec, version):
    """True when the Odoo major ``version`` satisfies ``spec``"""
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if item == "*":
            return True
        x = RE_VERSION_CMP.match(item)
        if x:
            op, num = x.group(1), int(x.group(2))
            if (
                (op == ">=" and version >= num)
                or (op == ">" and version > num)
                or (op == "<=" and version <= num)
                or (op == "<" and version < num)
            ):
                return True
            continue
        x = RE_VERSION_RANGE.match(item)
        if not x:
            raise ValueError("invalid version condition %r" % item)
        lo = int(x.group(1))
        hi = int(x.group(2)) if x.group(2) else lo
        if lo <= version <= hi:
            return True
    return False


RE_WHEN = re.compile(r"^\s*(\w+)\s*(!=|=)\s*(.+?)\s*$")


def parse_when(spec):
    """``a = x, y and b != z`` -> [(a, "=", [x, y]), (b, "!=", [z])]"""
    conditions = []
    for item in re.split(r"\s+and\s+", (spec or "").strip()):
        if not item:
            continue
        x = RE_WHEN.match(item)
        if not x:
            raise ValueError("invalid when condition %r" % item)
        values = [v.strip() for v in x.group(3).split(",") if v.strip()]
        if not values:
            raise ValueError("invalid when condition %r" % item)
        conditions.append((x.group(1), x.group(2), values))
    return conditions


def when_match(spec, values):
    """True when the Odoo context ``values`` satisfy every condition of spec.

    ``values`` holds the selection / boolean / many2one fields of the open
    record and the ``default_<name>`` keys of the action context (as
    ``<name>``). A value may be a list of equivalent forms, e.g. the id and
    the xmlid of a many2one record: ``=`` matches when any form is wanted.
    A missing value never matches, so the page is not shown where the
    condition cannot be checked. An empty spec always matches."""
    values = values or {}
    for name, op, wanted in parse_when(spec):
        if name not in values:
            return False
        value = values[name]
        forms = value if isinstance(value, (list, tuple, set)) else [value]
        # an empty value or a false boolean compares as "False"
        forms = [
            "False" if v is None or v is False or v == "" else "%s" % v for v in forms
        ] or ["False"]
        if any(f in wanted for f in forms) != (op == "="):
            return False
    return True


def when_count(spec):
    """Number of conditions of spec: a page with more conditions met is more
    specific and wins over a page with fewer"""
    return len(parse_when(spec))


INSTALLED_KINDS = ("module", "model")
RE_HELP_IF = re.compile(
    r"^[ \t]*\.\.[ \t]+help-if::[ \t]*(.*?)[ \t]*$", re.MULTILINE
)
RE_HELP_TOUR = re.compile(r"^[ \t]*\.\.[ \t]+help-tour::", re.MULTILINE)
# The module running the help-tour tours in the Odoo tab
TOUR_MODULE = "web_context_help_tour"
TOUR_LABELS = {"en_US": "Show me how", "it_IT": "Mostrami come"}
TOUR_ALIASES = (
    "new",
    "save",
    "discard",
    "search",
    "filters",
    "actions",
    "breadcrumb",
    "statusbar",
)
TOUR_KINDS = ("field", "button", "tab", "menu", "css")
TOUR_POSITIONS = ("auto", "top", "bottom", "left", "right")
RE_TOUR_NAME = re.compile(r"^[A-Za-z0-9_.-]+$")
VIDEO_EXTS = (".mp4", ".m4v", ".webm", ".ogv", ".ogg", ".mov")
VIDEO_TEXTS = {
    "en_US": ("The browser cannot play the video: ", "download it"),
    "it_IT": ("Il browser non riesce a riprodurre il video: ", "scaricalo"),
}


def parse_installed(spec):
    """Conditions of help-if: like parse_when(), names module or model only"""
    conditions = parse_when(spec)
    if not conditions:
        raise ValueError("empty help-if condition")
    for kind, _dummy, _dummy2 in conditions:
        if kind not in INSTALLED_KINDS:
            raise ValueError("invalid help-if condition %r" % kind)
    return conditions


def installed_match(spec, installed):
    """True when every condition of spec is met by ``installed``.

    ``installed`` is {"module": installed module names, "model": existing
    model names}. ``module = sale, purchase`` is met when any of them is
    installed, ``module != sale`` when none is; ``model`` likewise. Unknown
    (None) means nothing installed."""
    installed = installed or {}
    for kind, op, wanted in parse_installed(spec):
        present = installed.get(kind) or ()
        if any(name in present for name in wanted) != (op == "="):
            return False
    return True


def installed_names(help_dir, group):
    """{(kind, name)} named by the help-if conditions of the visible sources:
    the pages are rebuilt when one of them is installed or removed"""
    names = set()
    for _dummy, path in list_sources(help_dir, group).items():
        for spec in RE_HELP_IF.findall(read_text(path)):
            try:
                conditions = parse_installed(spec)
            except ValueError:
                continue
            for kind, _dummy, wanted in conditions:
                names.update((kind, name) for name in wanted)
        # help-tour is shown only with the tour module: built again when it
        # is installed or removed
        if RE_HELP_TOUR.search(read_text(path)):
            names.add(("module", TOUR_MODULE))
    return names


def version_group(major):
    for lo, hi, group in VERSION_GROUPS:
        if lo <= major <= hi:
            return group
    return VERSION_GROUPS[-1][2] if major > 20 else VERSION_GROUPS[0][2]


def split_lang(filename):
    """``page.it_IT.rst`` -> (``page.rst``, ``it_IT``)"""
    x = RE_LANG.match(filename)
    if x:
        return x.group("base") + ".rst", x.group("lang")
    return filename, DEFAULT_LANG


def list_sources(help_dir, group):
    """Return {filename: fullpath} of the RST sources visible for group"""
    sources = {}
    for subdir in (COMMON, group):
        path = os.path.join(help_dir, subdir)
        if not os.path.isdir(path):
            continue
        for fn in sorted(os.listdir(path)):
            if fn.endswith(".rst"):
                sources[fn] = os.path.join(path, fn)
    return sources


# Bumped when the HTML built from the same sources changes: pages are rebuilt
BUILD = 7


def checksum(help_dir, group, version=None):
    seed = "%s:%s:%s" % (BUILD, group, version or group_version(group))
    sha = hashlib.sha1(seed.encode("utf-8"))
    for fn, path in sorted(list_sources(help_dir, group).items()):
        sha.update(fn.encode("utf-8"))
        with open(path, "rb") as fd:
            sha.update(fd.read())
    return sha.hexdigest()


def resolve_include(help_dir, group, name, lang=DEFAULT_LANG):
    names = [name]
    if lang != DEFAULT_LANG and name.endswith(".rst"):
        names.insert(0, "%s.%s.rst" % (name[:-4], lang))
    for fn in names:
        for subdir in (group, COMMON):
            path = os.path.join(help_dir, subdir, fn)
            if os.path.isfile(path):
                return path
    return False


def read_text(path):
    with io.open(path, "r", encoding="utf-8") as fd:
        return fd.read()


class _LogStream(object):
    def write(self, text):
        _logger.debug(text.strip())


def _settings(help_dir, group, lang, fields_help, version=None, installed=None):
    return {
        "doctitle_xform": False,
        "sectsubtitle_xform": False,
        "report_level": 3,
        "halt_level": 5,
        "warning_stream": _LogStream(),
        "input_encoding": "unicode",
        "output_encoding": "unicode",
        "file_insertion_enabled": False,
        "raw_enabled": True,
        "embed_stylesheet": False,
        "stylesheet_path": "",
        "initial_header_level": 2,
        "wch_help_dir": help_dir,
        "wch_group": group,
        "wch_version": version or group_version(group),
        "wch_lang": lang,
        "wch_fields_help": fields_help,
        "wch_installed": installed,
    }


def _findall(node, condition):
    """docutils >= 0.18 obsoletes traverse() by findall()"""
    if hasattr(node, "findall"):
        return list(node.findall(condition))
    return node.traverse(condition)  # pragma: no cover


def _store(document, key, default):
    if not hasattr(document, key):
        setattr(document, key, default)
    return getattr(document, key)


class HelpPage(Directive):
    required_arguments = 1
    has_content = False
    option_spec = {
        "title": directives.unchanged,
        "model": directives.unchanged,
        "view": directives.unchanged,
        "view-type": directives.unchanged,
        "when": directives.unchanged,
        "priority": directives.positive_int,
    }

    def run(self):
        try:
            parse_when(self.options.get("when", ""))
        except ValueError as e:
            raise self.error("help-page: %s" % e)
        page = {
            "name": self.arguments[0].strip(),
            "title": self.options.get("title", ""),
            "model": self.options.get("model", ""),
            "view": ",".join(
                x.strip() for x in self.options.get("view", "").split(",") if x.strip()
            ),
            "view_type": self.options.get("view-type", ""),
            "when": self.options.get("when", "").strip(),
            "priority": self.options.get("priority"),
        }
        self.state.document.wch_page = page
        return []


MAX_INCLUDE_DEPTH = 10


class HelpInclude(Directive):
    required_arguments = 1
    has_content = False

    def run(self):
        settings = self.state.document.settings
        path = resolve_include(
            settings.wch_help_dir,
            settings.wch_group,
            self.arguments[0].strip(),
            settings.wch_lang,
        )
        if not path:
            raise self.error("help-include: file %s not found" % self.arguments[0])
        # Recursion is checked on the chain of the files that include this
        # one, not on every file included so far: a page may include many
        # files, and the same file may be included again in another branch.
        includer = self.state_machine.get_source_and_line(self.lineno)[0]
        parents = _store(self.state.document, "wch_include_parents", {})
        chain = []
        while includer and includer not in chain and len(chain) <= MAX_INCLUDE_DEPTH:
            chain.append(includer)
            includer = parents.get(includer)
        if path in chain or len(chain) > MAX_INCLUDE_DEPTH:
            raise self.error("help-include: recursive include of %s" % path)
        parents[path] = chain[0] if chain else None
        lines = read_text(path).splitlines()
        self.state_machine.insert_input(lines, path)
        return []


class HelpInherit(Directive):
    required_arguments = 1
    has_content = True
    option_spec = {
        "section": directives.unchanged,
        "position": lambda arg: directives.choice(arg, POSITIONS),
    }

    def run(self):
        position = self.options.get("position", "after")
        section = self.options.get("section", "")
        if not section and position in ("replace", "remove"):
            raise self.error("help-inherit: :section: required by %s" % position)
        _store(self.state.document, "wch_inherits", []).append(
            {
                "target": self.arguments[0].strip(),
                "section": section,
                "position": position,
                "content": "\n".join(self.content),
            }
        )
        return []


class HelpQuestion(Directive):
    optional_arguments = 1
    final_argument_whitespace = True
    has_content = True
    option_spec = {"auto": directives.flag, "model": directives.unchanged}

    def run(self):
        document = self.state.document
        if "auto" in self.options:
            model = self.options.get("model") or getattr(
                document, "wch_page", {}
            ).get("model")
            fields_help = document.settings.wch_fields_help
            if not model or not fields_help:
                return []
            # Marked: the FAQ page leaves them to the Fields page
            return [
                self._question(label, [help_text], classes=["wch-auto-q"])
                for (dummy, label, help_text) in fields_help(model)
            ]
        if not self.arguments:
            raise self.error("help-question: question text required")
        return [self._question(self.arguments[0], None)]

    def _question(self, question, answer, classes=None):
        box = nodes.container(classes=["wch-question"] + (classes or []))
        box["wch_question"] = question
        box += nodes.paragraph(question, question, classes=["wch-q"])
        body = nodes.container(classes=["wch-a"])
        if answer is None:
            self.state.nested_parse(self.content, self.content_offset, body)
        else:
            for text in answer:
                body += nodes.paragraph(text, text)
        box += body
        return box


class HelpVersion(Directive):
    """Keep the content only when the running Odoo version matches"""

    required_arguments = 1
    final_argument_whitespace = True
    has_content = True

    def run(self):
        version = self.state.document.settings.wch_version
        try:
            matched = version_match(self.arguments[0], version)
        except ValueError as e:
            raise self.error("help-version: %s" % e)
        if matched and self.content:
            # Like help-include: the content is read as if written in place,
            # so it may hold sections, lists and other directives
            self.state_machine.insert_input(
                list(self.content), self.content.source(0) or "<help-version>"
            )
        return []


class HelpIf(Directive):
    """Keep the content only when the modules / models condition is met"""

    required_arguments = 1
    final_argument_whitespace = True
    has_content = True

    def run(self):
        installed = self.state.document.settings.wch_installed
        try:
            matched = installed_match(self.arguments[0], installed)
        except ValueError as e:
            raise self.error("help-if: %s" % e)
        if matched and self.content:
            self.state_machine.insert_input(
                list(self.content), self.content.source(0) or "<help-if>"
            )
        return []


def tour_target(text):
    """Normalized target of a help-step, or ValueError"""
    target = re.sub(r"\s+", " ", text).strip()
    if target in TOUR_ALIASES:
        return target
    kind, sep, value = target.partition(":")
    if not sep or kind not in TOUR_KINDS or not value.strip():
        raise ValueError(
            "invalid target %r: use %s or one of %s"
            % (
                target,
                ", ".join("%s:<...>" % k for k in TOUR_KINDS),
                ", ".join(TOUR_ALIASES),
            )
        )
    return "%s:%s" % (kind, value.strip())


class HelpStep(Directive):
    """One step of a help-tour: the target to show and the text of the step"""

    required_arguments = 1
    final_argument_whitespace = True
    has_content = True
    option_spec = {
        "click": directives.flag,
        "position": lambda arg: directives.choice(arg, TOUR_POSITIONS),
    }

    def run(self):
        try:
            target = tour_target(self.arguments[0])
        except ValueError as e:
            raise self.error("help-step: %s" % e)
        if not self.content:
            raise self.error("help-step: the text of the step is required")
        box = nodes.container(classes=["wch-tour-step"])
        box["wch_step"] = {
            "target": target,
            "click": "click" in self.options,
            "position": self.options.get("position", "auto"),
        }
        self.state.nested_parse(self.content, self.content_offset, box)
        return [box]


class HelpVideo(Directive):
    """Video of the static directory of a module, as the image directive.

    The player is the one the page editor inserts: started by a click."""

    required_arguments = 1
    final_argument_whitespace = True
    option_spec = {"alt": directives.unchanged, "width": directives.unchanged}

    def run(self):
        settings = self.state.document.settings
        url = self.arguments[0].strip()
        path = url.split("?", 1)[0].split("#", 1)[0]
        if not path.startswith("/") or not path.lower().endswith(VIDEO_EXTS):
            raise self.error(
                "help-video: %r is not the URL of a video file (%s) of a module "
                "static directory" % (url, ", ".join(VIDEO_EXTS))
            )
        if ".." in path.split("/"):
            raise self.error("help-video: %r goes out of the directory" % url)
        width = (self.options.get("width") or "").strip() or "960px"
        if not re.match(r"^\d+(\.\d+)?(px|%|em|rem|vw)?$", width):
            raise self.error("help-video: invalid width %r" % width)
        if width.isdigit():
            width += "px"
        alt = re.sub(r"\s+", " ", self.options.get("alt") or "").strip()
        text, download = VIDEO_TEXTS.get(settings.wch_lang, VIDEO_TEXTS[DEFAULT_LANG])
        sep = "&" if "?" in url else "?"
        html = (
            '<p><video src="%(url)s" controls="" preload="metadata"'
            ' style="max-width:100%%; width:%(width)s;" title="%(title)s">'
            '%(text)s<a href="%(url)s%(sep)sdownload=1">%(download)s</a>.'
            "</video></p>"
        ) % {
            "url": escape(url),
            "width": escape(width),
            "title": escape(alt or os.path.basename(path)),
            "text": escape(text),
            "download": escape(download),
            "sep": sep,
        }
        return [nodes.raw("", html, format="html")]


# [`Text|link`], [:Text|link:]: a button, an action or a box of a flow which
# is a link too
RE_LINK_SCHEME = re.compile(r"^([a-zA-Z][a-zA-Z0-9+.-]*):")
LINK_SCHEMES = ("http", "https", "mailto")


def split_link(text):
    """ "Text|link" -> (text, link); link is "" when missing or when its
    scheme is not allowed, e.g. javascript:"""
    label, _sep, link = text.partition("|")
    # a link wrapped on two lines has no space inside
    link = re.sub(r"[\x00-\x20]+", "", link)
    scheme = RE_LINK_SCHEME.match(link)
    if scheme and scheme.group(1).lower() not in LINK_SCHEMES:
        link = ""
    return re.sub(r"\s+", " ", label).strip(), link


# help-flow: a status flow drawn as inline SVG, written as in Mermaid
# a state is a name, as a Python one, or [`any text`] or [`any text|link`]
FLOW_STATE = r"(\[`[^`]+`\]|[^\W\d]\w*)"
RE_FLOW_STATE = re.compile("^%s$" % FLOW_STATE, re.UNICODE)
RE_FLOW_EDGE = re.compile(
    r"^%s\s*-->\s*%s(?:\s+:\s+(.+))?$" % (FLOW_STATE, FLOW_STATE), re.UNICODE
)
RE_FLOW_LABEL = re.compile(r"^\[(`|:)(.+?)\1\]$")
FLOW_CHAR = 7.4  # estimated width of a character of the 13px text
FLOW_BOX_H = 40
FLOW_STYLES = {"`": "button", ":": "action"}
UNDERLINE = ' text-decoration="underline"'


def _flow_label(text):
    """(text, style, link) of an edge label: [`button`], [:action:], both
    also as "text|link", or plain"""
    text = (text or "").strip()
    match = RE_FLOW_LABEL.match(text)
    if not match:
        return text, "text", ""
    label, link = split_link(match.group(2))
    return label, FLOW_STYLES[match.group(1)], link


def flow_parse(lines):
    """lines "A --> B : label" or "A" -> (states, edges, links of the states);
    ValueError on a line that is neither"""
    states, edges, links = [], [], {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        match = RE_FLOW_EDGE.match(line)
        if match:
            sides = (match.group(1), match.group(2))
        elif RE_FLOW_STATE.match(line):
            sides = (line,)
        else:
            raise ValueError(line)
        names = []
        for side in sides:
            name, link = split_link(side[2:-2]) if side[0] == "[" else (side, "")
            if not name:
                raise ValueError(line)
            if name not in states:
                states.append(name)
            # one declaration of the link is enough for the box
            if link:
                links.setdefault(name, link)
            names.append(name)
        if match:
            if names[0] == names[1]:
                raise ValueError(line)
            edges.append((names[0], names[1], _flow_label(match.group(3))))
    return states, edges, links


def flow_layout(states, edges):
    """{state: (column, row)}: row 0 is the main line, built from the first
    state following the first arrow to a state not yet placed; the other
    states go below the state they come from"""
    place = {}
    current, column = states[0], 0
    while current is not None:
        place[current] = (column, 0)
        column += 1
        current = next(
            (t for s, t, _l in edges if s == current and t not in place), None
        )
    for name in states:
        if name in place:
            continue
        below = next((place[s][0] for s, t, _l in edges if t == name and s in place), 0)
        row = 1
        while (below, row) in place.values():
            below += 1
            if below >= column:
                below, row = 0, row + 1
        place[name] = (below, row)
    return place


def flow_svg(states, edges, title="", links=None):
    """The <svg> of the flow. The colours follow the page (currentColor and
    the accent of the help window), so it works in light and dark mode"""
    links = links or {}
    place = flow_layout(states, edges)

    def linked(link, svg):
        return '<a href="%s">%s</a>' % (escape(link), svg) if link else svg

    widths = [len(label[0]) * FLOW_CHAR for _s, _t, label in edges] or [0]
    box_w = int(max(90, max(len(n) for n in states) * FLOW_CHAR + 28))
    gap = int(max(80, max(widths) + 36))
    columns = max(c for c, _r in place.values()) + 1
    rows = max(r for _c, r in place.values()) + 1
    # room above the main line for the arrows that skip a state
    skip = any(
        place[s][1] == 0 and place[t][1] == 0 and abs(place[s][0] - place[t][0]) > 1
        for s, t, _l in edges
    )
    top = 50 if skip else 10
    row_h = FLOW_BOX_H + 66
    width = columns * box_w + (columns - 1) * gap + 20
    height = top + (rows - 1) * row_h + FLOW_BOX_H + (30 if rows == 1 else 10)

    def corner(name):
        column, row = place[name]
        return 10 + column * (box_w + gap), top + row * row_h

    marker = (
        "wchflow" + hashlib.md5(repr((states, edges)).encode("utf-8")).hexdigest()[:8]
    )
    arrows, labels = [], []
    min_x, max_x = 0, width
    pairs = set((s, t) for s, t, _l in edges)
    for source, target, (text, style, link) in edges:
        x1, y1 = corner(source)
        x2, y2 = corner(target)
        (c1, r1), (c2, r2) = place[source], place[target]
        both = (target, source) in pairs
        anchor = "middle"
        if r1 == r2 and abs(c1 - c2) == 1:
            forward = c2 > c1
            y = y1 + (12 if forward else FLOW_BOX_H - 12)
            start = x1 + box_w if forward else x1
            end = x2 if forward else x2 + box_w
            path = "M%d %d L%d %d" % (start, y, end, y)
            lx, ly = (start + end) / 2.0, y - 7 if forward else y + 18
        elif r1 == r2:
            forward = c2 > c1
            sx, ex = x1 + box_w / 2.0, x2 + box_w / 2.0
            edge_y = y1 if forward else y1 + FLOW_BOX_H
            bend = edge_y - 40 if forward else edge_y + 40
            path = "M%d %d C%d %d %d %d %d %d" % (
                sx,
                edge_y,
                sx,
                bend,
                ex,
                bend,
                ex,
                edge_y,
            )
            lx, ly = (sx + ex) / 2.0, bend + (6 if forward else 4)
        else:
            down = r2 > r1
            shift = (-14 if down else 14) if both else 0
            sx = x1 + box_w / 2.0 + shift
            ex = x2 + box_w / 2.0 + shift
            sy = y1 + FLOW_BOX_H if down else y1
            ey = y2 if down else y2 + FLOW_BOX_H
            path = "M%d %d L%d %d" % (sx, sy, ex, ey)
            # the labels of a couple of arrows go on the two sides
            anchor = "end" if both and down else "start"
            # a slanted arrow has its label near the start, off the other labels
            at = 0.5 if c1 == c2 else 0.3
            lx = sx + (ex - sx) * at + (-8 if anchor == "end" else 8)
            ly = sy + (ey - sy) * at + 4
        arrows.append(
            '<path d="%s" fill="none" stroke="currentColor" stroke-width="1.5" '
            'marker-end="url(#%s)"/>' % (path, marker)
        )
        if not text:
            continue
        size = len(text) * FLOW_CHAR
        left = {"start": lx, "middle": lx - size / 2.0, "end": lx - size}[anchor]
        # a label may go out of the boxes: the drawing gets wider
        min_x = min(min_x, int(left) - 8)
        max_x = max(max_x, int(left + size) + 8)
        frame = []
        if style == "button":
            frame.append(
                '<rect x="%d" y="%d" width="%d" height="18" rx="4" fill="none" '
                'pointer-events="all" stroke="currentColor" stroke-opacity="0.5"/>'
                % (left - 4, ly - 13, size + 8)
            )
        elif style == "action":
            for line_y in (ly - 13, ly + 5):
                frame.append(
                    '<path d="M%d %d H%d" stroke="currentColor" '
                    'stroke-opacity="0.6" stroke-width="1.5"/>'
                    % (left - 4, line_y, left + size + 4)
                )
        frame.append(
            '<text x="%d" y="%d" text-anchor="%s" fill="currentColor"%s>%s</text>'
            % (lx, ly, anchor, UNDERLINE if link else "", escape(text))
        )
        labels.append(linked(link, "".join(frame)))
    boxes = []
    for name in states:
        x, y = corner(name)
        link = links.get(name)
        box = (
            '<rect x="%d" y="%d" width="%d" height="%d" rx="6" fill="none" '
            'pointer-events="all" stroke-width="2" '
            'style="stroke:var(--wch-accent, #714b67)"/>'
            '<text x="%d" y="%d" text-anchor="middle" font-weight="600" '
            'fill="currentColor"%s>%s</text>'
            % (
                x,
                y,
                box_w,
                FLOW_BOX_H,
                x + box_w / 2.0,
                y + 25,
                UNDERLINE if link else "",
                escape(name),
            )
        )
        boxes.append(linked(link, box))
    return (
        '<svg class="wch-flow" xmlns="http://www.w3.org/2000/svg" '
        'viewBox="%d 0 %d %d" width="%d" role="%s" aria-label="%s" '
        'style="max-width:100%%; height:auto; font-size:13px">'
        '<defs><marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M0 0 L10 5 L0 10 z" fill="currentColor"/></marker></defs>'
        "%s%s%s</svg>"
        % (
            min_x,
            max_x - min_x,
            height,
            max_x - min_x,
            "group" if links or any(e[2][2] for e in edges) else "img",
            escape(title or ", ".join(states)),
            marker,
            "".join(arrows),
            "".join(boxes),
            "".join(labels),
        )
    )


class HelpFlow(Directive):
    """Status flow, one arrow a line as in Mermaid:

    .. help-flow::
       :alt: Life of an invoice

       Draft --> Posted : [`Confirm`]
       Posted --> [`In Payment|#pay`] : [`Pay|#pay`]

    A state is a name without spaces and symbols, or [`any text`], or
    [`any text|link`]. A label written [`...`] is shown as a button,
    [:...:] as an action."""

    has_content = True
    option_spec = {"alt": directives.unchanged}

    def run(self):
        try:
            states, edges, links = flow_parse(self.content)
        except ValueError as exc:
            raise self.error("help-flow: invalid line %s" % exc)
        if not states:
            raise self.error("help-flow: no state")
        alt = re.sub(r"\s+", " ", self.options.get("alt") or "").strip()
        html = "<p>%s</p>" % flow_svg(states, edges, alt, links)
        return [nodes.raw("", html, format="html")]


class HelpTour(Directive):
    """Guided tour run in the Odoo tab: a button followed by its hidden steps.

    Shown only when the tour module is installed; the steps travel with the
    button, so each language and Odoo version gets its own text."""

    required_arguments = 1
    has_content = True
    option_spec = {"label": directives.unchanged}

    def run(self):
        settings = self.state.document.settings
        name = self.arguments[0].strip()
        if not RE_TOUR_NAME.match(name):
            raise self.error("help-tour: invalid name %r" % name)
        holder = nodes.container()
        self.state.nested_parse(self.content, self.content_offset, holder)
        steps, messages = [], []
        for node in holder.children:
            if isinstance(node, nodes.system_message):
                messages.append(node)
            elif isinstance(node, nodes.container) and node.get("wch_step"):
                steps.append(node)
            else:
                raise self.error("help-tour: only help-step blocks are allowed")
        if not steps:
            raise self.error("help-tour: %s has no help-step" % name)
        if not installed_match("module = %s" % TOUR_MODULE, settings.wch_installed):
            return messages
        label = re.sub(r"\s+", " ", self.options.get("label") or "").strip()
        label = label or TOUR_LABELS.get(settings.wch_lang, TOUR_LABELS[DEFAULT_LANG])
        button = nodes.raw(
            "",
            '<div class="wch-help-tour">\n'
            '<p class="wch-tour-bar"><a href="#" class="wch-tour wch-tour-button"'
            ' data-tour="%s">%s</a></p>\n'
            '<div class="wch-tour-steps" hidden>' % (escape(name), escape(label)),
            format="html",
        )
        button["wch_label"] = label
        result = messages + [button]
        for step in steps:
            info = step["wch_step"]
            result.append(
                nodes.raw(
                    "",
                    '<div class="wch-tour-step" data-target="%s" data-click="%s"'
                    ' data-position="%s">'
                    % (
                        escape(info["target"]),
                        "1" if info["click"] else "0",
                        escape(info["position"]),
                    ),
                    format="html",
                )
            )
            result.extend(step.children)
            result.append(nodes.raw("", "</div>", format="html"))
        result.append(nodes.raw("", "</div>\n</div>", format="html"))
        return result


def version_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    """:version:`16|text;>=17|text`: inline text of the first matching version"""
    version = inliner.document.settings.wch_version
    chosen = ""
    alternatives = nodes.unescape(text).split(";")
    # Checked before choosing: a ";" in the text must fail on every version,
    # not only on the versions after the first match
    for alternative in alternatives:
        if "|" not in alternative:
            msg = inliner.reporter.error(
                "version: %r has no condition" % alternative, line=lineno
            )
            return [inliner.problematic(rawtext, rawtext, msg)], [msg]
    for alternative in alternatives:
        spec, value = alternative.split("|", 1)
        try:
            if version_match(spec, version):
                # a leading space is kept: menu\ :version:`>=17| (gear icon)`
                chosen = re.sub(r"\s+", " ", value).rstrip()
                break
        except ValueError as e:
            msg = inliner.reporter.error("version: %s" % e, line=lineno)
            return [inliner.problematic(rawtext, rawtext, msg)], [msg]
    if not chosen:
        return [], []
    # The chosen text keeps the inline markup (**bold**, *italic*)
    return inliner.parse(chosen, lineno, inliner, inliner.parent)


def _data_role(kind):
    def role(name, rawtext, text, lineno, inliner, options=None, content=None):
        # A role wrapped on two lines has a newline in its label
        text = re.sub(r"\s+", " ", nodes.unescape(text)).strip()
        label, target = text, text
        x = re.match(r"^(.*?)\s*<([^<>]+)>$", text)
        if x:
            label, target = x.group(1), x.group(2)
        html = '<a href="#" class="wch-%s" data-%s="%s">%s</a>' % (
            kind,
            kind,
            escape(target),
            escape(label),
        )
        node = nodes.raw(rawtext, html, format="html")
        node["wch_label"] = label
        return [node], []

    return role


directives.register_directive("help-page", HelpPage)
directives.register_directive("help-include", HelpInclude)
directives.register_directive("help-inherit", HelpInherit)
directives.register_directive("help-question", HelpQuestion)
directives.register_directive("help-version", HelpVersion)
directives.register_directive("help-if", HelpIf)
directives.register_directive("help-video", HelpVideo)
directives.register_directive("help-flow", HelpFlow)
directives.register_directive("help-tour", HelpTour)
directives.register_directive("help-step", HelpStep)
roles.register_local_role("version", version_role)
roles.register_local_role("field", _data_role("field"))
roles.register_local_role("tour", _data_role("tour"))


# Python 2 narrow builds (Odoo 10) cannot build a character out of the
# basic plane, e.g. the U+1F6DF icon: its substitution becomes an HTML entity
NARROW_UNICODE = sys.maxunicode < 0x10FFFF
RE_ASTRAL_SUBST = re.compile(
    r"^(?P<indent>[ \t]*)\.\.[ \t]+\|(?P<name>[^|]+)\|[ \t]+unicode::[ \t]+"
    r"(?:U\+|u\+|0x|x|\\x|\\u|\\U)?(?P<code>[0-9A-Fa-f]{5,6})[ \t]*$",
    re.MULTILINE,
)


# the label has no ":", the link may have it, e.g. https:
RE_ACTION = re.compile(r"\[:([^:\[\]|]+(?:\|[^\[\]]*?)?):\]")
RE_ACTION_OPEN = re.compile(r"\[:[^:\[\]|]+\|[^\[\]]*$")


def _join_action_links(document):
    """Docutils turns a web or mail address into a reference, splitting the
    text of [:Label|https://...:]: join the pieces again"""
    for ref in list(_findall(document, nodes.reference)):
        parent = ref.parent
        index = parent.index(ref)
        if "name" in ref or index == 0 or index + 1 >= len(parent.children):
            continue
        before, after = parent.children[index - 1], parent.children[index + 1]
        if not (
            isinstance(before, nodes.Text)
            and isinstance(after, nodes.Text)
            and RE_ACTION_OPEN.search(before.astext())
            and ":]" in after.astext()
        ):
            continue
        text = nodes.Text(before.astext() + ref.astext() + after.astext())
        parent.remove(after)
        parent.remove(ref)
        parent.replace(before, text)


def action_frames(document):
    """[:Label:] -> <span class="wch-action">Label</span>, an action (e.g. an
    entry of the Actions menu), shown with the upper and lower border only;
    [:Label|link:] -> <a class="wch-action" href="link">Label</a>.

    The syntax is plain text for docutils; literal text is left as written."""
    _join_action_links(document)
    for node in list(_findall(document, nodes.Text)):
        parent = node.parent
        text = node.astext()
        if isinstance(parent, (nodes.literal, nodes.FixedTextElement)):
            continue
        # split() gives text, label, text, label, ..., text
        parts = RE_ACTION.split(text)
        if len(parts) == 1:
            continue
        new = []
        for index, part in enumerate(parts):
            if index % 2:
                label, link = split_link(part)
                if link:
                    new.append(
                        nodes.reference(
                            label, label, refuri=link, classes=["wch-action"]
                        )
                    )
                else:
                    new.append(nodes.inline(label, label, classes=["wch-action"]))
            elif part:
                new.append(nodes.Text(part))
        parent.replace(node, new)
    return document


def button_frames(document):
    """[`Label`] -> <span class="wch-button">Label</span>;
    [`Label|link`] -> <a class="wch-button" href="link">Label</a>;
    [``Label``] -> <span class="wch-tab">Label</span>;
    [:Label:] -> <span class="wch-action">Label</span>, see action_frames().

    Docutils reads [`Label`] as "[", a title reference (the default role) and
    "]", and [``Label``] as "[", an inline literal and "]": the three become
    one inline node, the label in a frame (a tab has no bottom line). Literal
    blocks hold no such node, so the syntax can still be shown there."""
    for kind, node_class, css in (
        (nodes.title_reference, nodes.title_reference, "wch-button"),
        (nodes.literal, nodes.literal, "wch-tab"),
    ):
        for ref in _findall(document, kind):
            parent = ref.parent
            index = parent.index(ref)
            if index == 0 or index + 1 >= len(parent.children):
                continue
            before, after = parent.children[index - 1], parent.children[index + 1]
            if not (
                isinstance(before, nodes.Text)
                and isinstance(after, nodes.Text)
                and before.astext().endswith("[")
                and after.astext().startswith("]")
            ):
                continue
            if css == "wch-button":
                label, link = split_link(ref.astext())
            else:
                label, link = re.sub(r"\s+", " ", ref.astext()).strip(), ""
            if link:
                frame = nodes.reference(
                    ref.rawsource, label, refuri=link, classes=[css]
                )
            else:
                frame = nodes.inline(ref.rawsource, label, classes=[css])
            parent.replace(before, nodes.Text(before.astext()[:-1]))
            parent.replace(after, nodes.Text(after.astext()[1:]))
            parent.replace(ref, frame)
    return action_frames(document)


def _narrow_unicode(text):
    """Astral unicode substitutions turned into raw HTML entities"""

    def raw(x):
        return "%(indent)s.. |%(name)s| raw:: html\n\n%(indent)s   &#x%(code)s;" % {
            "indent": x.group("indent"),
            "name": x.group("name"),
            "code": x.group("code").upper(),
        }

    return RE_ASTRAL_SUBST.sub(raw, text)


def parse(
    text,
    source_path,
    help_dir,
    group,
    lang=DEFAULT_LANG,
    fields_help=None,
    version=None,
    installed=None,
):
    """Parse RST text for the Odoo major ``version``; return the doctree.

    ``installed`` holds the installed modules and models, see installed_match().

    ``document.wch_page`` holds the help-page options (or None),
    ``document.wch_inherits`` the help-inherit instructions."""
    if isinstance(text, bytes):  # pragma: no cover - Python 2 str
        text = text.decode("utf-8")
    if NARROW_UNICODE:  # pragma: no cover - Python 2 narrow build
        text = _narrow_unicode(text)
    document = core.publish_doctree(
        text,
        source_path=source_path,
        settings_overrides=_settings(
            help_dir, group, lang, fields_help, version, installed
        ),
    )
    button_frames(document)
    _store(document, "wch_page", None)
    _store(document, "wch_inherits", [])
    return document


def parse_file(
    path,
    help_dir,
    group,
    lang=DEFAULT_LANG,
    fields_help=None,
    version=None,
    installed=None,
):
    return parse(
        read_text(path), path, help_dir, group, lang, fields_help, version, installed
    )


def find_section(document, label):
    for node in _findall(document, nodes.section):
        if label in node["ids"] or label in node["names"]:
            return node
    return None


def apply_inherit(
    document,
    inherit,
    help_dir,
    group,
    lang,
    fields_help=None,
    version=None,
    installed=None,
):
    """Apply one help-inherit instruction to a page doctree; return success"""
    position = inherit["position"]
    if inherit["section"]:
        target = find_section(document, inherit["section"])
        if target is None:
            return False
    else:
        target = None
    new_nodes = []
    if position != "remove":
        new_nodes = parse(
            inherit["content"],
            "<inherit>",
            help_dir,
            group,
            lang,
            fields_help,
            version,
            installed,
        ).children[:]
    if target is None:
        if position == "before":
            for node in reversed(new_nodes):
                document.insert(0, node)
        else:
            document.extend(new_nodes)
        return True
    parent = target.parent
    index = parent.index(target)
    if position == "remove":
        parent.remove(target)
    elif position == "replace":
        parent.remove(target)
        for node in reversed(new_nodes):
            parent.insert(index, node)
    elif position == "before":
        for node in reversed(new_nodes):
            parent.insert(index, node)
    else:
        for node in reversed(new_nodes):
            parent.insert(index + 1, node)
    return True


def to_html(document):
    """Render a doctree to an HTML fragment"""
    publisher = core.Publisher(
        reader=DoctreeReader(parser_name="null"),
        source=docio.DocTreeInput(document),
        destination_class=docio.StringOutput,
    )
    publisher.set_writer("html")
    publisher.process_programmatic_settings(
        None,
        {
            "output_encoding": "unicode",
            "embed_stylesheet": False,
            "stylesheet_path": "",
            "report_level": 5,
            "warning_stream": _LogStream(),
        },
        None,
    )
    publisher.set_destination(None, None)
    publisher.publish()
    return publisher.writer.parts["body"]


def page_title(document, page):
    if page and page.get("title"):
        return page["title"]
    for node in _findall(document, nodes.title):
        return node.astext()
    return page["name"] if page else ""


RE_AUTO_ID = re.compile(r"^id[0-9]+$")


def _label(section):
    named = set(nodes.make_id(x) for x in section["names"])
    ids = [x for x in section["ids"] if x in named]
    if ids:
        return ids[0]
    ids = [x for x in section["ids"] if not RE_AUTO_ID.match(x)]
    return (ids or section["ids"] or [""])[0]


def _plain(node):
    """Text of node; raw HTML of the roles gives its label only"""
    if isinstance(node, nodes.raw):
        return node.get("wch_label", "")
    if isinstance(node, nodes.Text):
        return node.astext()
    sep = "\n\n" if isinstance(node, (nodes.container, nodes.section)) else ""
    return sep.join(_plain(child) for child in node.children)


def extract_sections(document):
    """Return [{label, title, text, question}] used by the full-text search.

    Sections are flattened: the text of a section excludes its subsections.
    Each help-question is also returned as its own entry."""
    result = []
    for section in _findall(document, nodes.section):
        title = section.next_node(nodes.title)
        texts = [
            _plain(child)
            for child in section.children
            if not isinstance(child, (nodes.section, nodes.title))
        ]
        result.append(
            {
                "label": _label(section),
                "title": title.astext() if title else "",
                "text": "\n".join(texts),
                "question": "",
            }
        )
    for box in _findall(document, nodes.container):
        if box.get("wch_question"):
            section = box.parent
            while section is not None and not isinstance(section, nodes.section):
                section = section.parent
            answer = _plain(box.children[1]) if len(box.children) > 1 else ""
            result.append(
                {
                    "label": _label(section) if section is not None else "",
                    "title": box["wch_question"],
                    "text": answer,
                    "question": box["wch_question"],
                }
            )
    return result
