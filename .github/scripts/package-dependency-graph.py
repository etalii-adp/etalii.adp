#!/usr/bin/env python3
"""Writes package-dependencies.dgr: the packages and core components of ADP and what each depends on, as a dependency
graph that Plicea opens (its kind adp/knowledge-dependency-graph, a .dgr file of JSON).

The edges are read from the clones of the etalii-adp repositories beside this one (../<repository>, as the cloud
sessions, Fractal and the Mac mini hold them): the project references of the standalone host's .csproj files, the
Gradle modules of the IntelliJ host, the imports between the folders of the Visual Studio Code host, the Notion add-ons
and Plicea, the $ref between the JSON Schemas of the languages here, the PROVENANCE files of what one repository copies
from another, and the workflows that publish a site from another repository. What no manifest of a reachable clone
states (the EtAlii.Lark packages, the desktop host's atd) is declared below, each with the file and words that show it;
the script refuses to write when such evidence is gone.

    python .github/scripts/package-dependency-graph.py                  writes package-dependencies.dgr
    python .github/scripts/package-dependency-graph.py --only plicea    a graph of Plicea and what it needs directly
    python .github/scripts/package-dependency-graph.py --only plicea-tools --out tools.dgr
                                                                        the section on Plicea's tools alone
    python .github/scripts/package-dependency-graph.py --check          exits 1 when the file differs from the clones
    python .github/scripts/package-dependency-graph.py --list           the families --only takes

A node depends on the nodes to its right, as ADP's dependency graph reads: the languages stand at the right, the
published packages at the left. Each family (a repository) keeps its own band of rows; its repository is the node's
owner. A missing clone leaves its family out, with a warning. The last section, plicea-tools, is about Plicea's tools
alone: a node for each tool of each set, for the code the tools share and for the areas of core Plicea, with the tools
left, the shared code in the middle and core right; an arrow that goes against that is named on it.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ADP = os.path.normpath(os.path.join(HERE, '..', '..'))
ROOT = os.path.dirname(ADP)
OUT = os.path.join(ADP, 'package-dependencies.dgr')

STANDALONE = 'etAlii.adp.ide.standalone'
VSCODE = 'etalii.adp.ide.vscode'
INTELLIJ = 'etalii.adp.ide.intellij'
NOTION = 'etalii.adp.ide.notion'
PLICEA = 'etalii.adp.ide.plicea'
AKMEON = 'etalii.adp.ide.akmeon'

# the families, top to bottom: the --only name, the owner the nodes say, and the clone they are read from
FAMILIES = [
    ('lark', 'vrenken/EtAlii.Lark', None),
    ('desktop', 'etalii.adp.ide.desktop', None),
    ('intellij', INTELLIJ, INTELLIJ),
    ('vscode', VSCODE, VSCODE),
    ('notion', NOTION, NOTION),
    ('adp', 'etalii.adp', 'etalii.adp'),
    ('standalone', 'etalii.adp.ide.standalone', STANDALONE),
    ('plicea', PLICEA, PLICEA),
    ('plicea-tools', 'etalii.adp.ide.plicea (tools)', PLICEA),
    ('akmeon', AKMEON, AKMEON),
    ('sites', 'websites', None),
    ('planned', 'planned hosts', None),
]

nodes: dict[str, dict] = {}
edges: dict[tuple[str, str], str | None] = {}
warnings: list[str] = []


def clone(repository: str) -> str:
    return os.path.join(ROOT, repository)


def have(repository: str) -> bool:
    return os.path.isdir(os.path.join(clone(repository), '.git'))


def tracked(repository: str, *paths: str) -> list[str]:
    out = subprocess.run(['git', '-C', clone(repository), 'ls-files', '--', *paths], capture_output=True, text=True, check=True)
    return [line for line in out.stdout.splitlines() if line]


def read(repository: str, path: str) -> str:
    with open(os.path.join(clone(repository), path), encoding='utf-8', errors='replace') as handle:
        return handle.read()


def node(id: str, label: str, family: str, state: str = 'done') -> None:
    nodes.setdefault(id, {'id': id, 'label': label, 'family': family, 'state': state})


def edge(source: str, target: str, label: str | None = None) -> None:
    if source != target:
        edges.setdefault((source, target), label)


def evidence(repository: str, path: str, words: str) -> bool:
    """Whether a file of a clone still says what a declared node or edge rests on; a missing clone is no refusal."""
    if not have(repository):
        return False
    full = os.path.join(clone(repository), path)
    if not os.path.exists(full) or words not in read(repository, path):
        sys.exit(f'{repository}/{path} no longer says "{words}": correct the declaration in {os.path.basename(__file__)}')
    return True


IMPORT = re.compile(r"""(?:\bfrom|\bimport\(|\brequire\(|^import)\s*['"]([^'"\n]+)['"]""", re.M)


def imports(repository: str, folder: str, unit) -> dict[tuple[str, str], int]:
    """The imports from one unit of a folder to another, by the unit each file is in."""
    found: dict[tuple[str, str], int] = defaultdict(int)
    for path in tracked(repository, folder):
        if not re.search(r'\.(ts|tsx|mts|mjs|cjs|js)$', path) or '/test' in path or path.endswith('.test.ts'):
            continue
        source = unit(path)
        if source is None:
            continue
        for match in IMPORT.finditer(read(repository, path)):
            spec = match.group(1)
            if spec.startswith('.'):
                target = unit(os.path.normpath(os.path.join(os.path.dirname(path), spec)).replace(os.sep, '/'))
            elif spec.startswith('@etalii/'):
                target = 'npm:' + spec
            else:
                continue
            if target is not None and target != source:
                found[(source, target)] += 1
    return found


# ---- etalii.adp: the languages and the definitions -----------------------------------------------------------------

LANGUAGES = {
    'fbl': 'FBL', 'disl': 'DISL', 'did': 'DID', 'desl': 'DESL', 'ded': 'DED', 'edsl': 'EDSL', 'edd': 'EDD', 'atd': 'ATD',
}


def adp() -> None:
    for name, label in LANGUAGES.items():
        schema = os.path.join(ADP, 'specifications', name, f'{name}.schema.json')
        node(f'lang-{name}', label if os.path.exists(schema) else f'{label} (placeholder)', 'adp', 'done' if os.path.exists(schema) else 'todo')
    for name in LANGUAGES:
        schema = os.path.join(ADP, 'specifications', name, f'{name}.schema.json')
        if os.path.exists(schema):
            for target in set(re.findall(r'"\$ref":\s*"https://akmeon\.net/([a-z]+)/schema/', open(schema, encoding='utf-8').read())):
                edge(f'lang-{name}', f'lang-{target}')
    # what a definition language stores is a tool of a type its specification language specifies
    for stored, specified in (('did', 'disl'), ('ded', 'desl'), ('edd', 'edsl')):
        prose = glob.glob(os.path.join(ADP, 'specifications', stored, '*-specification.md'))
        if prose and LANGUAGES[specified] in open(prose[0], encoding='utf-8').read():
            edge(f'lang-{stored}', f'lang-{specified}')
    endings = {'.dis': 'disl', '.des': 'desl', '.fbl': 'fbl', '.atd': 'atd'}
    for kind, label in (('diagrams', 'Diagram definitions'), ('designers', 'Designer definitions'), ('editors', 'Editor definitions')):
        node(f'defs-{kind}', label, 'adp')
        for path in os.listdir(os.path.join(ADP, 'definitions', kind)):
            for ending, language in endings.items():
                if path.endswith(ending):
                    edge(f'defs-{kind}', f'lang-{language}')


# ---- what no reachable manifest states -----------------------------------------------------------------------------

def declared() -> None:
    # EtAlii.Lark: one LALR(1) library, published for four ecosystems from vrenken/EtAlii.Lark
    if evidence(STANDALONE, 'src/backend/EtAlii.Adp.Specification.Fbl/EtAlii.Adp.Specification.Fbl.csproj', 'EtAlii.Lark'):
        node('lark-nuget', 'EtAlii.Lark (NuGet)', 'lark')
    if evidence(INTELLIJ, 'fbl/build.gradle.kts', 'net.etalii:etalii-lark'):
        node('lark-maven', 'etalii-lark (Maven)', 'lark')
    if evidence(PLICEA, 'package.json', '"@etalii/lark"'):
        node('lark-npm', '@etalii/lark (npm)', 'lark')
    # the desktop host builds atd and its language server from this repository's grammar (build.yml, descriptions)
    if evidence('etalii.adp', '.github/workflows/build.yml', 'ATD_SPEC_DIR'):
        node('desktop-atd', 'Desktop host: atd, atd-lsp', 'desktop')
        edge('desktop-atd', 'lang-atd', 'implements')
    for family, label in (('eclipse', 'Eclipse host'), ('claude', 'Claude host'), ('thinkrail', 'ThinkRail host')):
        # a repository that holds no more than its README, its licence and the checks of its files builds nothing yet
        repository = f'etalii.adp.ide.{family}'
        if have(repository) and not [p for p in tracked(repository) if not p.startswith(('.', 'CLAUDE.md', 'LICENSE', 'README.md'))]:
            node(f'{family}-host', label, 'planned', 'todo')


# ---- the standalone host -------------------------------------------------------------------------------------------

def short(project: str) -> str:
    return project.removeprefix('EtAlii.Adp.') if project != 'EtAlii.Adp' else 'EtAlii.Adp'


def references(text: str) -> list[str]:
    return re.findall(r'ProjectReference Include="([^"]+)"', text)


def standalone() -> None:
    projects = [p for p in tracked(STANDALONE, 'src/backend/*.csproj') if 'Test' not in p]
    groups = {'diagrams': 'Diagram modules', 'designers': 'Designer modules', 'editors': 'Editor modules'}
    for path in projects:
        name = short(os.path.basename(path)[:-7])
        node(f'sa-{name}', name, 'standalone')
    node('sa-client', 'Web client', 'standalone')
    node('sa-api', 'gRPC API', 'standalone')
    node('sa-host', 'Standalone host', 'standalone')
    for group, label in groups.items():
        count = len({p.split('/')[2] for p in tracked(STANDALONE, f'src/{group}/*/backend/*.csproj')})
        node(f'sa-{group}', f'{label} ({count})', 'standalone')
    for path in projects:
        name = short(os.path.basename(path)[:-7])
        text = read(STANDALONE, path)
        for reference in references(text):
            parts = reference.replace('\\', '/').split('/')
            if '*' in reference:
                group = next((g for g in groups if g in parts), None)
                if group:
                    edge(f'sa-{name}', f'sa-{group}')
            elif parts[-1].endswith('.csproj') and 'Test' not in parts[-1]:
                edge(f'sa-{name}', f'sa-{short(parts[-1][:-7])}')
        if 'Include="EtAlii.Lark"' in text and 'lark-nuget' in nodes:
            edge(f'sa-{name}', 'lark-nuget')
        if 'Protobuf Include' in text:
            edge(f'sa-{name}', 'sa-api')
    for group in groups:
        for path in tracked(STANDALONE, f'src/{group}/*/backend/*.csproj'):
            if 'Test' in path:
                continue
            for reference in references(read(STANDALONE, path)):
                target = short(reference.replace('\\', '/').split('/')[-1][:-7])
                if f'sa-{target}' in nodes:
                    edge(f'sa-{group}', f'sa-{target}')
        for path in tracked(STANDALONE, f'src/{group}/*/definition/provenance.json'):
            if json.loads(read(STANDALONE, path)).get('repository') == 'etalii-adp/etalii.adp':
                edge(f'sa-{group}', f'defs-{group}', 'copies')
        if tracked(STANDALONE, f'src/{group}/*/api/*.proto'):
            edge(f'sa-{group}', 'sa-api')
    workspaces = json.loads(read(STANDALONE, 'src/package.json')).get('workspaces', [])
    for group in groups:
        if f'{group}/*/client' in workspaces:
            edge('sa-client', f'sa-{group}')
    if 'buf generate ../api' in read(STANDALONE, 'src/client/package.json'):
        edge('sa-client', 'sa-api')
    edge('sa-host', 'sa-Backend.Service')
    edge('sa-host', 'sa-client')
    edge('sa-Specification.Disl', 'lang-disl', 'implements')
    edge('sa-Specification.Fbl', 'lang-fbl', 'implements')
    edge('sa-Designer', 'lang-desl', 'implements')


# ---- the IntelliJ host ---------------------------------------------------------------------------------------------

def intellij() -> None:
    root = read(INTELLIJ, 'build.gradle.kts')
    plugin = re.search(r'<name>([^<]+)</name>', read(INTELLIJ, 'src/main/resources/META-INF/plugin.xml')).group(1)
    node('ij-plugin', 'IntelliJ plug-in', 'intellij')
    included = re.findall(r'"([a-z]+)"', re.search(r'include\(([^)]*)\)', read(INTELLIJ, 'settings.gradle.kts')).group(1))
    for module in included:
        if module != 'testing':
            node(f'ij-{module}', f'{module} module', 'intellij')
    for module in re.findall(r'pluginComposedModule\(implementation\(project\(":(\w+)"\)\)\)', root):
        edge('ij-plugin', f'ij-{module}')
    for module in included:
        if module == 'testing':
            continue
        text = read(INTELLIJ, f'{module}/build.gradle.kts')
        for target in re.findall(r'^\s*(?:implementation|api)\(project\(":(\w+)"\)\)', text, re.M):
            edge(f'ij-{module}', f'ij-{target}')
        if 'net.etalii:etalii-lark' in text and 'lark-maven' in nodes:
            edge(f'ij-{module}', 'lark-maven')
    if 'ij-fbl' in nodes:
        edge('ij-fbl', 'lang-fbl', 'implements')
    if 'ij-atd' in nodes and 'desktop-atd' in nodes and evidence(INTELLIJ, 'atd/build.gradle.kts', 'atd-lsp'):
        edge('ij-atd', 'desktop-atd')
    del plugin


# ---- the Visual Studio Code host -----------------------------------------------------------------------------------

def provenance_targets(repository: str, text: str) -> set[str]:
    """The nodes a PROVENANCE table names as where its files came from."""
    found = set()
    for row in re.findall(r'^\|[^|]*\|\s*`?([\w.]+)`?\s*\|\s*`([^`]+)`', text, re.M):
        source, path = row
        if source == 'etalii.adp' and path.startswith('definitions/'):
            found.add('defs-' + path.split('/')[1])
        elif source == 'etalii.adp.ide.standalone' and path.startswith('src/'):
            found.add('sa-' + path.split('/')[1])
        elif source == 'etalii.adp.ide.vscode' and path.startswith('src/core/'):
            found.add('vs-core/' + path.split('/')[2])
    return found


def vscode() -> None:
    node('vs-package', 'VS Code extension', 'vscode')
    node('vs-definitions', 'Tool definitions (copies)', 'vscode')

    def unit(path: str) -> str | None:
        parts = path.split('/')
        if len(parts) < 3 or parts[0] != 'src':
            return None
        if parts[1] == 'core':
            return f'core/{parts[2]}' if len(parts) > 3 else None
        return parts[1]

    labels = {'extension': 'Extension host', 'webview': 'Webview'}
    for folder in sorted({unit(p) for p in tracked(VSCODE, 'src') if unit(p)}):
        node(f'vs-{folder}', labels.get(folder, folder), 'vscode')
    for (source, target), _ in sorted(imports(VSCODE, 'src', unit).items()):
        if f'vs-{target}' in nodes:
            edge(f'vs-{source}', f'vs-{target}')
    for path in tracked(VSCODE, 'definitions/*/PROVENANCE.md'):
        for target in provenance_targets(VSCODE, read(VSCODE, path)):
            if target in nodes:
                edge('vs-definitions', target, 'copies')
    manifest = read(VSCODE, 'package.json')
    if 'sync-definitions' in manifest:
        edge('vs-extension', 'vs-definitions')
    for entry in ('extension', 'webview'):
        edge('vs-package', f'vs-{entry}')
    if 'desktop-atd' in nodes and evidence(VSCODE, 'package.json', 'fetch-atd-lsp'):
        edge('vs-extension', 'desktop-atd')
    edge('vs-core/disl', 'lang-disl', 'implements')
    edge('vs-core/desl', 'lang-desl', 'implements')
    edge('vs-core/fbl', 'lang-fbl', 'implements')


# ---- the Notion add-ons --------------------------------------------------------------------------------------------

def notion() -> None:
    labels = {'fbl': 'FBL library (copy)', 'disl': 'DISL interpreter', 'history': 'History', 'store': 'Store', 'canvas': 'Canvas', 'panels': 'Panels', 'frame': 'Frame'}

    def unit(path: str) -> str | None:
        parts = path.split('/')
        if parts[0] == 'src' and len(parts) > 2 and parts[1] in labels:
            return parts[1]
        if parts[0] == 'service':
            return 'service'
        return None

    for part, label in labels.items():
        node(f'no-{part}', label, 'notion')
    node('no-service', 'Service (Worker)', 'notion')
    addons = sorted({p.split('/')[1] for p in tracked(NOTION, 'addons/*/addon.json')})
    node('no-addons', f'Notion add-ons ({len(addons)})', 'notion')
    for (source, target), _ in sorted(imports(NOTION, 'src', unit).items()):
        edge(f'no-{source}', f'no-{target}')
    for addon in addons:
        for target in provenance_targets(NOTION, read(NOTION, f'addons/{addon}/PROVENANCE.md')):
            if target in nodes:
                edge('no-addons', target, 'copies')
    for target in provenance_targets(NOTION, read(NOTION, 'src/fbl/PROVENANCE.md')):
        if target in nodes:
            edge('no-fbl', target, 'copies')
    edge('no-addons', 'no-frame')
    if evidence(NOTION, 'src/store/session.ts', 'service'):
        edge('no-store', 'no-service')
    edge('no-disl', 'lang-disl', 'implements')


# ---- Plicea --------------------------------------------------------------------------------------------------------

PLICEA_UNITS = {
    'core/client': 'Pages', 'core/storage': 'Storage', 'core/service': 'Service core', 'core/disk': 'Project on disk',
    'core/git': 'Git', 'service': 'Program', 'desktop': 'Desktop app', 'container': 'Container',
    'collaboration-relay': 'Git relay', 'tools': 'Tool contract', 'tools/adp-users': 'ADP users tools',
    'tools/adp-admin': 'Admin tools', 'tools/base': 'Base tools', 'tools/github': 'GitHub tools', 'tools/ide': 'IDE tools',
}


def plicea() -> None:
    def unit(path: str) -> str | None:
        parts = path.split('/')
        if len(parts) < 2 or parts[0] != 'src':
            return None
        if parts[1] == 'core':
            return f'core/{parts[2]}' if len(parts) > 3 else None
        if parts[1] == 'tools':
            if len(parts) > 3 and not parts[2].startswith('_'):
                return f'tools/{parts[2]}'
            return 'tools'
        return parts[1] if len(parts) > 2 else None

    for key, label in PLICEA_UNITS.items():
        node(f'pl-{key}', label, 'plicea')
    for (source, target), _ in sorted(imports(PLICEA, 'src', unit).items()):
        if target == 'npm:@etalii/lark' and 'lark-npm' in nodes:
            edge(f'pl-{source}', 'lark-npm')
        elif f'pl-{target}' in nodes and f'pl-{source}' in nodes:
            edge(f'pl-{source}', f'pl-{target}')
    # the desktop app and the container run the program the build makes (dist/workspace/adp-workspace.mjs)
    if evidence(PLICEA, 'src/desktop/main.cjs', 'adp-workspace.mjs'):
        edge('pl-desktop', 'pl-service')
    if evidence(PLICEA, 'src/container/Dockerfile', 'adp-workspace.mjs'):
        edge('pl-container', 'pl-service')
    # what a release publishes (release.yml, winget.mjs)
    if evidence(PLICEA, '.github/workflows/release.yml', 'winget install EtAlii.Adp.Plicea.Desktop'):
        node('pl-winget-desktop', 'winget Plicea.Desktop', 'plicea')
        node('pl-winget-service', 'winget Plicea.Service', 'plicea')
        edge('pl-winget-desktop', 'pl-desktop')
        edge('pl-winget-service', 'pl-service')
    if evidence(PLICEA, '.github/workflows/release.yml', 'holds the program, its README and a Dockerfile'):
        node('pl-download', 'Hostable download', 'plicea')
        edge('pl-download', 'pl-service')
        edge('pl-download', 'pl-container')
    # the npm packages: on develop once src/npm/pack.mjs is there, in review until then
    packed = os.path.exists(os.path.join(clone(PLICEA), 'src', 'npm', 'pack.mjs'))
    state = 'done' if packed else 'doing'
    node('pl-npm-service', '@etalii/adp-plicea-service', 'plicea', state)
    node('pl-npm-desktop', '@etalii/adp-plicea-desktop', 'plicea', state)
    node('pl-npm-plicea', '@etalii/plicea', 'plicea', state)
    edge('pl-npm-service', 'pl-service')
    edge('pl-npm-desktop', 'pl-desktop')
    edge('pl-npm-plicea', 'pl-npm-desktop')


# ---- the Plicea tools and the core code of Plicea they use ------------------------------------------------------

# the core areas a tool reaches, by the start of their path, most precise first
CORE_AREAS = [
    ('src/core/client/common/tool/shared', 'Shared tool parts'),
    ('src/core/client/common/tool', 'Tool kit'),
    ('src/core/client', 'Pages'),
    ('src/core/storage/collaborate', 'Collaborate store'),
    ('src/core/storage', 'Storage'),
    ('src/core/git', 'Git'),
    ('src/core/disk', 'Project on disk'),
    ('src/core/service', 'Service core'),
    ('src/core/log', 'Logging'),
]


def plicea_tools() -> None:
    """One node for each tool of each set, for the code the tools share and for the areas of core Plicea, with the
    imports between them: a tool's on other tools, on shared tool code and on core, and core's on a tool."""
    sets = sorted({p.split('/')[2] for p in tracked(PLICEA, 'src/tools/*/*/tool.ts')})

    def unit(path: str) -> str | None:
        for start, _ in CORE_AREAS:
            if path == start or path.startswith(start + '/') or path.startswith(start + '.'):
                return start
        parts = path.split('/')
        if len(parts) < 3 or parts[:2] != ['src', 'tools']:
            return None
        if len(parts) == 3 or parts[2].startswith('_'):
            return 'src/tools'
        if parts[2:4] == ['base', 'designers'] and len(parts) > 5:
            return '/'.join(parts[:5])
        if parts[2] in sets and len(parts) > 4:
            return f'src/tools/{parts[2]}/{parts[3]}' if not parts[3].startswith('_') else f'src/tools/{parts[2]}/_'
        return None

    for start, label in CORE_AREAS:
        node('pt-' + start.removeprefix('src/'), label, 'plicea-tools')
        nodes['pt-' + start.removeprefix('src/')]['role'] = 'core'
    node('pt-tools', 'Tool contract', 'plicea-tools')
    nodes['pt-tools']['role'] = 'shared'
    # the generic designers a tool shows its document in (base/designers), which are no tools of their own
    for folder in sorted({p.split('/')[4] for p in tracked(PLICEA, 'src/tools/base/designers/*/*')}):
        node(f'pt-tools/base/designers/{folder}', f'{folder} designer', 'plicea-tools')
        nodes[f'pt-tools/base/designers/{folder}']['role'] = 'shared'
    for kit in sets:
        if tracked(PLICEA, f'src/tools/{kit}/_*'):
            node(f'pt-tools/{kit}/_', f'{kit} shared', 'plicea-tools')
            nodes[f'pt-tools/{kit}/_']['role'] = 'shared'
        for path in tracked(PLICEA, f'src/tools/{kit}/*/tool.ts'):
            tool = path.split('/')[3]
            node(f'pt-tools/{kit}/{tool}', tool, 'plicea-tools')
            nodes[f'pt-tools/{kit}/{tool}'].update(role='tool', set=kit)
    for (source, target), _ in sorted(imports(PLICEA, 'src', unit).items()):
        a, b = 'pt-' + source.removeprefix('src/'), 'pt-' + target.removeprefix('src/')
        # this section is about the tools: what core reaches within itself is in the Plicea family above
        if a in nodes and b in nodes and not (nodes[a].get('role') == 'core' and nodes[b].get('role') == 'core'):
            edge(a, b)
    # what goes against the layers, named on the arrow: core that imports a tool, and two tools that import each other
    for (a, b) in list(edges):
        if a.startswith('pt-') and b.startswith('pt-'):
            if nodes[a].get('role') == 'core' and nodes[b].get('role') != 'core':
                edges[(a, b)] = 'core imports it'
            elif nodes[a].get('role') != 'core' and nodes[b].get('role') != 'core' and (b, a) in edges:
                edges[(a, b)] = 'cycle'


# ---- Akmeon and the websites ---------------------------------------------------------------------------------------

ENTRIES = {
    'etalii-adp/etalii.adp.ide.intellij': 'ij-plugin', 'etalii-adp/etalii.adp.ide.vscode': 'vs-package',
    'etalii-adp/etalii.adp.ide.standalone': 'sa-host', 'etalii-adp/etalii.adp.ide.notion': 'no-addons',
}


def akmeon() -> None:
    node('ak-site', 'Akmeon site', 'akmeon')
    for path in tracked(AKMEON, 'sources/*/source.lock.json'):
        for repository in re.findall(r'"repository":\s*"([^"]+)"', read(AKMEON, path)):
            if ENTRIES.get(repository) in nodes:
                edge('ak-site', ENTRIES[repository], 'reads')
    for path in tracked(AKMEON, 'src/content/reference/*/*/source/*.schema.json'):
        language = path.split('/')[3]
        if f'lang-{language}' in nodes:
            edge('ak-site', f'lang-{language}', 'copies')


def sites() -> None:
    published = (
        ('etalii.adp.ide.akmeon.site', '.github/workflows/publish.yml', 'repository: etalii-adp/etalii.adp.ide.akmeon', 'site-akmeon', 'akmeon.net (docs, schemas)', ['ak-site']),
        ('etalii.adp.ide.plicea.site', '.github/workflows/publish.yml', 'repository: etalii-adp/etalii.adp.ide.plicea', 'site-plicea', 'plicea.net (online version)', ['pl-core/client', 'pl-collaboration-relay']),
        ('etalii.adp.site', '.github/workflows/deploy.yml', 'repository: etalii-adp/etalii.adp.ide.notion', 'site-etalii', 'etalii.net', ['ak-site', 'no-addons']),
    )
    for repository, path, words, id, label, targets in published:
        if evidence(repository, path, words):
            node(id, label, 'sites')
            for target in targets:
                if target in nodes:
                    edge(id, target)


# ---- the graph -----------------------------------------------------------------------------------------------------

def gather() -> None:
    adp()
    declared()
    for family, _, repository in FAMILIES:
        if repository and repository != 'etalii.adp' and not have(repository):
            warnings.append(f'no clone of {repository} beside etalii.adp: its family is left out')
    for family, read_family in (('standalone', standalone), ('intellij', intellij), ('vscode', vscode), ('notion', notion), ('plicea', plicea), ('plicea-tools', plicea_tools), ('akmeon', akmeon)):
        repository = next(r for f, _, r in FAMILIES if f == family)
        if have(repository):
            read_family()
    sites()
    for source, target in list(edges):
        if source not in nodes or target not in nodes:
            del edges[(source, target)]


def narrowed(only: set[str]) -> None:
    keep = {id for id, n in nodes.items() if n['family'] in only}
    keep |= {target for (source, target) in edges if source in keep}
    for id in list(nodes):
        if id not in keep:
            del nodes[id]
    for key in list(edges):
        if key[0] not in keep or key[1] not in keep:
            del edges[key]


def components(ids: set[str], pairs: list[tuple[str, str]]) -> tuple[dict[str, int], list[set[str]]]:
    """The strongly connected components of a graph (Tarjan), so that a cycle stands in one column."""
    graph = defaultdict(list)
    for source, target in pairs:
        graph[source].append(target)
    index, low, on, stack, of, groups = {}, {}, set(), [], {}, []
    counter = [0]

    def visit(v: str) -> None:
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on.add(v)
        for w in graph[v]:
            if w not in index:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            group = set()
            while True:
                w = stack.pop()
                on.discard(w)
                of[w] = len(groups)
                group.add(w)
                if w == v:
                    break
            groups.append(group)

    sys.setrecursionlimit(10000)
    for v in sorted(ids):
        if v not in index:
            visit(v)
    return of, groups


def layered(ids: set[str], pairs: list[tuple[str, str]]) -> dict[str, int]:
    """A column for each node, so that a node stands left of what it depends on and a cycle stands in one column:
    the longest way from it to a node that depends on nothing, counted from the right."""
    of, groups = components(ids, pairs)
    after = defaultdict(set)
    for source, target in pairs:
        if of[source] != of[target]:
            after[of[source]].add(of[target])
    height: dict[int, int] = {}

    def depth(group: int) -> int:
        if group not in height:
            height[group] = 1 + max((depth(g) for g in after[group]), default=-1)
        return height[group]

    tallest = max((depth(g) for g in range(len(groups))), default=0)
    linked = {id for pair in pairs for id in pair}
    return {id: (tallest - depth(of[id]) if id in linked else 0) for id in ids}


def section_columns(members: list[dict]) -> dict[str, int]:
    """The Plicea tools in columns of their own: the tools left, by what they import of each other, then the code
    they share, then core. Core importing a tool is drawn, and does not move the tool."""
    column, at = {}, 0
    for role in ('tool', 'shared', 'core'):
        ids = {n['id'] for n in members if n.get('role') == role}
        pairs = [(a, b) for (a, b) in edges if a in ids and b in ids]
        placed = layered(ids, pairs)
        for id, c in placed.items():
            column[id] = at + c
        at += max(placed.values(), default=-1) + 1
    return column


def laid_out() -> list[dict]:
    sectioned = {id for id, n in nodes.items() if n['family'] == 'plicea-tools'}
    rest = set(nodes) - sectioned
    column = layered(rest, [(a, b) for (a, b) in edges if a in rest and b in rest])
    column.update(section_columns([nodes[id] for id in sectioned]))
    order = [f for f, _, _ in FAMILIES]
    owners = {f: o for f, o, _ in FAMILIES}
    placed, row = [], 0
    for family in order:
        members = [n for n in nodes.values() if n['family'] == family]
        if not members:
            continue
        if family == 'plicea-tools':
            members.sort(key=lambda n: (n.get('set', ''), n['label']))
        by_column = defaultdict(list)
        for n in members:
            by_column[column[n['id']]].append(n)
        for c, stacked in by_column.items():
            for i, n in enumerate(stacked):
                placed.append({'id': n['id'], 'label': n['label'], 'x': c * 240, 'row': row + i, 'state': n['state'], 'owner': owners[family]})
        row += max(len(s) for s in by_column.values()) + 1
    placed.sort(key=lambda n: (n['row'], n['x']))
    return placed


def document() -> str:
    elements = laid_out()
    relations = []
    for (source, target), label in sorted(edges.items()):
        relation = {'id': f'{source}>{target}', 'from': source, 'to': target}
        if label:
            relation['label'] = label
        relations.append(relation)
    return json.dumps({'elements': elements, 'relations': relations}, indent=2, ensure_ascii=False) + '\n'


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--only', help='comma-separated families, with what they need directly')
    parser.add_argument('--out', default=OUT, help='where to write the graph (default: package-dependencies.dgr)')
    parser.add_argument('--check', action='store_true', help='exit 1 when the file differs from what the clones say')
    parser.add_argument('--list', action='store_true', help='list the families')
    arguments = parser.parse_args()
    if arguments.list:
        for family, owner, _ in FAMILIES:
            print(f'{family:<12}{owner}')
        return 0
    gather()
    if arguments.only:
        only = {f.strip() for f in arguments.only.split(',')}
        unknown = only - {f for f, _, _ in FAMILIES}
        if unknown:
            sys.exit(f'no family {", ".join(sorted(unknown))}; --list names them')
        narrowed(only)
    for warning in warnings:
        print(f'warning: {warning}', file=sys.stderr)
    text = document()
    if arguments.check:
        current = open(arguments.out, encoding='utf-8').read() if os.path.exists(arguments.out) else ''
        if current != text:
            print(f'{arguments.out} differs from what the clones say: run the script again', file=sys.stderr)
            return 1
        return 0
    with open(arguments.out, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write(text)
    print(f'{arguments.out}: {len(nodes)} nodes, {len(edges)} dependencies')
    return 0


if __name__ == '__main__':
    sys.exit(main())
