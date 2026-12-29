# Shared settings of this folder. Committed with the project.
id: 8pyj1w75p3hxpr0x0rrt3fqph
name: "ADP Project"
kind: adp/structure-solution@0.0.1
icon: eye
accepts: [adp/structure-group, adp/data-ontology-owl, adp/data-gis-geojson, adp/data-gis-nvg, adp/analysis-map, adp/ai-model, adp/ai-prompt-queue, adp/ai-anthropic-project, adp/ai-agent, adp/analysis-view, adp/web-page, adp/component-web, adp/structure-group, adp/quality-test-suite, adp/knowledge-mind-map, adp/knowledge-dependency-graph, adp/knowledge-designer, adp/knowledge-scribbles, adp/requirements-hierarchical-designer, adp/arts-music-engraving, adp/document-markdown, adp/content-bookmark-website, adp/data-query-sql, adp/application-web, adp/application-service, adp/platform-data-store, adp/github-spec-kit]
children:
  - { id: d3hrap6nspwq0f4udxvhrnn51, file: CLAUDE.md, name: "CLAUDE", kind: adp/document-markdown@0.0.1 }
  - { id: 41xhla1ki0wjc828t45nkqqsk, file: README.md, name: "README", kind: adp/document-markdown@0.0.1 }
  - { id: 67wjvza9wg19owmr6k8f8fgyg, file: architecture.md, name: "architecture", kind: adp/document-markdown@0.0.1 }
  - { id: 25o6vxtblffxo02vekyvqdjak, file: Specifications.speckit.yaml, name: "Specifications", kind: adp/github-spec-kit@0.0.1, icon: reqtree }
  - { id: 1wtw6mihohbaclxfmz8ttck4i, file: goal-and-requirements.md, name: "goal-and-requirements", kind: adp/document-markdown@0.0.1 }
  - { id: 6ao8zv8c6xlztdlup3a1nozqf, file: prompt-queue.prompts.md, name: "Prompt queue", kind: adp/ai-prompt-queue@0.0.1, icon: chat }
  - { id: 96mdwc072gxhux9xswb81dd65, folder: hosts }
  - { id: 50pedxhji7xh20p1hn0kqanvd, file: ideas.mm, name: "Ideas", kind: adp/knowledge-mind-map@0.0.1 }
  - { id: kvqxaoqa0lxpziz055cvw4eyo, file: package-dependencies.dgr, name: "Package dependency", kind: adp/knowledge-dependency-graph@0.0.1 }
  - { id: 6j3pjg48kq0quh47qliblo3pe, file: claude-project.claude-project.yaml, name: "Claude Project", kind: adp/ai-anthropic-project@0.0.1 }
  - { id: eorgokzn7nx3cu8vl9rf3s1x5, file: new-hierarchical-requirements.requirements.md, name: "New hierarchical requirements", kind: adp/requirements-hierarchical-designer@0.0.1 }
  - { id: eagmtvwp250ker1cvk2fc31c5, file: target-audience.mm, name: "Target audience + Use cases", kind: adp/knowledge-mind-map@0.0.1 }
canvas:
  - { note: 0rggaly1ttpa9who2ry1l64af, by: "test", at: "2026-12-09T00:48:41.227Z", colour: blue, box: { x: 520, y: -485, width: 220, height: 150 }, text: "This canvas shows the primary directions to find out information related to the ADP initiative. " }
  - { from: 6ao8zv8c6xlztdlup3a1nozqf, to: 25o6vxtblffxo02vekyvqdjak }
