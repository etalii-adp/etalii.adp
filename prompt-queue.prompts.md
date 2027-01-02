<!-- ded: 0.2 designer: etalii/prompt-queue -->
# Claude prompt queue

<!-- Each item under Prompts is one prompt to give an AI: [ ] prepared, [ ] with (processing) after its type being processed, [x] processed. Its type is the bold text after the box, its prompt the lines indented under it. Leave line 1 as it is. -->

## Prompts

- [x] **Visualization**
  In the top-right of the document panel there are a few buttons that configure how the document content should be represented to the user. There are some improvements that we need to do, as per the following list:

  - The order of the buttons matters. The most usefull variant should be right-most. The least usefull (most often "Text") should be right.
  - Each button has an icon. If you don't have an icon yet for some of the buttons then find them.
  - The toggle buttons to use should be from the following list:
    ○ Diagram
    ○ Table
    ○ Form
    ○ Map
    ○ Graph
    ○ Designer (for example for HTML)
    ○ Rich text (which is markdown but also for other formats)
    ○ Text for all non-rich-text visualizations. 
    ○  Canvas => will be used for groups and areas.
  - There are some document editor that currently have  a canvas button, but that does not make sense as it just opens the parent area/group canvas.
  - There are some document pages that also have toggle buttons on other header rows, these should be consolidated into the primary (and only) visualization toggle principle as per above description.

  Make an inventory first, and If there are document views that you cannot map on the above list of buttons then let me know.
- [x] **Administration**
  Add an administration page with the page url "admin". 
  - By default it should be hosted on the same port as the primary user portal, however it should also be possible to host it using a different port.
  - The default admin username / password are mandatory to be set at first access of the portal (use the same console link code approach).
  - Until the admin portal is configured the user portal remains offline.
  - At startup the admin portal also requires a folder to be selected in which all user data is stored. This should be one .adp file for user settings + then the user workspaces and in that the folders for all git repositories.
  - The admin needs to be able to see and manage the users, including deletion, locking out etc.
  - For each user he can also see the details of the user account + the list of workspaces + below them the repositories. The admin can request size calculations on repo and workspace level. He can also see the git details like origins etc, but of course cannot access any of the authentication/authorization related data (like tokens/passwords).
  - In terms of implementation: Take the tools concept as available on the primary user interface and re-apply it to define and implement the admin pages. I.e. define "admin-*" tools and put them under admin/tools.
  - Use the same layout and panels as also used on the normal user portal. When code is shared move it to a common folder. 
  This means that the information on the admin page is also presented as a file and logical hierarchy, and therefore the content also needs to be committed to GIT when changed. Keep as much patterns and code logic the same.
- [x] **Project creation**
  When creating a project, the user should be pushed into also configuring a remote git origin. Reason is that without it the data will only live locally which is not a good thing.
  - Therefore facilitate the configuration of remote git repositories, including faster configuration of the usual suspects like github, azure and the likes.
  - If a git repo is not backed by a remote origin there should be a constant warning in the bottom status bar making this very clear.
  - As with normal IntelliJ / Rebased functionalities, the user needs to be able to reconfigure the origins afterwards. If done correctly the warning goes away.
- [x] **Sketching / Drawing canvas**
  Create a new tool for a new .adp file document. The tool should be technically named "knowledge-scribbles", and mentioned to the user as "Scribbles".
  It should facilitate the following:

  - It's a canvas, but people can draw on it. Use the default zoom/pan controls.
  - All information is stored in the yaml file. 
  - The user should be able to draw with different pen type, stroke types and markers, be able to add a wide range of SVG based, grouped primitives from the toolbox (using drag and drop), be able to change the colors (also afterwards). Implement a wide range and make sure that you can easily extend it in the future. 
  - There are also a lot of connection lines like bezier curves, rectangular, rounded. And of course with controllable begin/end types, thickness color etc. Of course the primitives should have anchor points for the connection lines to attach to.
  - The users should also have access to two types of eraser: stroke based and 'area' based (i.e. with an increasing size.
  - Everything is stored as typed objects in in the yaml + as streams of vector coordinates.
  - The user can also select, deselect of one and multiple items, and then move, rotate and/or scale them. 
  - Of course undo and redo using the existing patterns are also implemented as how users expect it. 
  - People should also be able to add texts in any form: labels, memos, font selection, size, thickness etc. Of course also editable. 
  - Create a few example files for this that showcase all different tool capabilities, including scribbles.


  In the context menu of the scribble document canvas add a "Collaborate" option. 
  - When pressed it provides the user with a URL on which someone else can also view the scribble canvas. 
  - This view only shows the canvas and on the right the toolbox and property grid, on the top the breadcrumb header (names + icons but not interactable), and the settings dropdown with the light/dark/follow system theme settings. 
  - This view is not loading any data from the local system but gets its data + all changes/deltas through a websocket / webrtc P2P connection. 
  - When active, the users see each others mouse cursors moving over the canvas + any changes they apply. 
  - Undo/redo can be triggered from the connecting clients, but they are handled centrally on the hosting client. 
  - A link is time-bound, and can only be used for a limited time. The link codes are also random, so that they cannot be guessed.
  - Just like in mural the users can decide to track each other using buttons in the bottom of the document canvas, which makes them follow the other users view position, panning and zooming. 
  - The hosting user has the option to give the users a read-only view or full edit view. 
  - The hosting user can also disconnect users. 
  - The hosting user can also add additional links, for people that join later. 
  - All users need to provide a short name for the collaboration, and they get a simple avatar icon assigned just like how Mural works. 
  - Connectivity is arranged using WebSockets and STUN/TURN servers. Use common sense, practical defaults. 
  - Only that specific scribble canvas is shared. Nothing else.
- [x] **AI / MCP**
  - [X] MCP interface.
  - [X] Put the tool specific mcp functions in a subfolder.
  - [X] Settings page.
- [x] **AI / Agent settings**
  Related to the AI agent networking settings:

  - Hide the settings when they are not relevant for the chosen options (like AI/ACP)
- [x] **Fixes**
  Apply the following small fixes:
  - The canvas (for areas and groups) should also be represented using a text editor tool. i.e. there is always a .adp file for them. This should be clear by the corresponding Text toggle button in the top-right of the document pane. 
  - Allow the icon color to be changed. i.e. the icons that can be configured in the hierarchy.
- [x] **Git**
  Double-clicking a change in the commit window does not always open up the diff viewer.
- [x] **Git**
  In the commit panel
  - reduce the space left and right of the checkbox and the icon. Take the same margins of the hierarchy as a starting point.
  - Use the icon that is specified for the document / area / group / folder.
- [x] **AI / Agent Dialog**
  Wire the settings and the chat dialog together so that a chat dialog can happen. Do not wire any tools in it yet.
- [x] **AI / Agent Dialog**
  Improve the chat dialog:

  - Where possible, make the text not appear when finished, but add it incrementally as it comes through the endpoints.
  - Make sure that text is styled correctly with the information that it contains.
- [x] **AI / Agent Dialog**
  as an experiment extend the causal loop diagram tool with the agentic capabilities we described in the specification here. i.e. I want to talk with the agent about CLD's and also want it to make changes to it.
- [x] **AI / Agent Dialog**
  Related to the AI agent/chat dialog.

  - Change the send button into an enter icon, i.e. an arrow going down and left.
  - Make the "About <Something>" button above the text input hierarchically, i.e. show the whole hierarchical path, both in the hierarchy, but also when items in a document are selected.
- [x] **AI / Agent Dialog**
  Related to the AI capability:
  - Make the agent also discover content from the hierarchy, and also enable it to add new content.
- [x] **AI / Agent Dialog**
  Related to the AI agent capabilities:
  - Take the causal loop diagram agent interface as an example, and apply it to the following tools: "knowledge designer", "map view", "geojson view", "scribbles", group and area canvas, markdown.
  - Make the system prompt configurable in the agent settings.
- [ ] **Cloud based GIT access + LocalDB**
- [x] **Workspace settings panel**
  - Keyboard shortcuts.
  - List of usable tools.
- [x]
  In the Atlas project demo and example, add documents that showcase the following tools: causal loop diagram, mindmap, knowledge designer. Make sure that the information and content presented makes sense from the Atlas project.
- [ ]
  Improve tool-typed document add ability.
- [x] **Scribble**
  Except for the 'drawing', 'connect', 'basic shapes' and 'text', make the other toolbox 'categories' collapsed by default.
- [x] **Canvas**
  - Remove the header that is right of the the button in the left-top corner of the document canvas that activates the previous document.
  Improve the notification in the left bottom of the document canvas that describes "Your own layout … Use shared layout". 
  - Correct so that the options are: "Revert to shared layout" and "Update shared layout"
- [x] **Pipeline canvas**
  The pipeline canvas cannot be panned / zoomed using the mouse.
- [ ] **General / Validation**
  Backend based errors and validations
  - [ ] Per tool.
- [ ] **General / Security**
  The only file actions should be git based. Anything that runs any other command should be ignored/halted.
- [x] **Panel positioning**
  - Replace the checkboxes with icons to the Move to targets. Make the current location read-only. Take a look at how it is done in intellij / rebased.
- [x] **Compare/diff**
  Add two synchronized horizontal scrollbars so that the right content that not fits in the view can be made visible.
- [x]
  In a new thread related to the experiment / hosted application:
  - Make sure the mindmap, timeline, dependency graph and causal loop diagram as are shown in the smart meter example are also available in the Atlas showcase (i.e. the project that is first visible on both the local and cloud hosted instances.
  - In the scribbles toolbox, make all content also two columns responsive to one, just like in the connect/draw and write sections. 
  - In the group/area canvas, the notification at the left bottom wrt the own or shared layout is not easy to read in terms of links. Change it to the following where the Bold items are the links:
  You're own layout, saved in .user.adp. Revert to or Update shared layout.
  - The pipeline canvases cannot be panned / zoomed using the mouse - use the same concept as the area/group panning and zooming.
  - Introduce a settings popup at the corresponding places in the UI. Use the settings approach from IntelliJ / Rebased, and make the settings layered so that they can be stored in the host instance, user profile, workspace, and project. Make at least the keyboard settings accessible in there, but also the view settings etc. 
  - In the commit panel reduce the space left and right of the checkbox and the icon. Take the same margins of the hierarchy as a starting point. Also Use the icon that is specified for the document / area / group / folder.
  In the git diff / conflict resolution view, add two synchronized horizontal scrollbars so that the right content that not fits in the view can be made visible.
- [x] **Map view**
  When zooming in and out the map views flicker occasionally.
  When zooming in and out on the map the tiles or complete map occasionally still flickers. Check out how it is done on https://www.openstreetbrowser.org/ and reapply it here.
- [x] **Startup**
  The startup time of the IDE is taking longer. Add skeleton loader placeholders for each of the panels.
- [x]
  When hovering over the scribbles tool, make the shift button toggle the "select" toolbox entry, and when the shift gets deselected the previous tool get selected again. Selection using the toolbox should remain as-is
- [x] **Scribble**
  In the scribble view the right context menu option should always show the shortcuts on the right, even if nothing is selected and the menu item is disabled.
- [x] **Admin**
  Admin portal:
  In the admin portal the toolbox "nothing can be added to the administration here" message should follow the label styles as per the user portal, which includes font color and margin to the left. Also check out the separator lines.
- [x] **Deployment**
  New name
  Move the experiments / hosted application to the corresponding etalli.adp.ide.ak repository. Also move the build pipelines. Keep the spec kit specifications in etalii.adp.
  The build pipeline of that repository should do three things: deploy the application to the etalii.net/adp portal. I.e. it was on the https://etalii.net/adp/experiment/hosting location, but now should be accessible on: 
  https://etalii.net/adp/experiment/hosting 
  adTwo client side installers: 1 standalone executable, that has no
- [x] **Mindmap**
  - Make the node colors configurable using the normal color picker principles in the property grid.
  - Allow for reordering of sibblings (visually updated in realtime)
  - Allow for nodes to be collapsed/expanded.
- [x] **Settings**
  Add a settings entry in which the tools that can be used for the project can be selected/deselected. In case they are deselected they also do not get loaded, and if no tool for a specific content kind is available is only viewable as text.
- [x]
  In a new thread:
  - The release pipelines and quality test suite pipelines are still not showing as a diagram in the atlas demo project.
  - The current pipeline diagrams do not drag the view but rather the content. Check out how it works on the area/group canvas and re-apply it there. 
  - The causal loop diagram tool is not used nor visible in the atlas project, only the text tool is used. 
  - For the mindmap tool: Make the node colors configurable using the normal color picker principles in the property grid. Also allow for reordering of the mindmap sibblings (visually updated in realtime), and allow for nodes to be collapsed/expanded. In terms of node adding/deletion introduce a context menu as well as introduce keyboard shortcuts. Look into other ADP hosts for the mindmap keyboard shortcuts to use.
  - On the settings panel: Add an entry in which the tools that can be used for the project can be selected/deselected. In case they are deselected they also do not get loaded, and if no tool for a specific content kind is available is only viewable as text. 
  In the admin portal the toolbox "nothing can be added to the administration here" message should follow the label styles as per the user portal, which includes font color and margin to the left. Also check out the separator lines. (check out the screenshots)
- [x]
  Create a help => About dialog, and on it show the version. + a link to a version history page
- [x] **Settings**
  - The collaboration settings cannot be found through the search box.
  - Bring the settings panel in the admin portal in sync with the user settings panel. It currently looks very ugly. Find reusable concepts and put them in a common folder
- [x] **Canvas**
  - When visible the navigate 'up' button on the document panel should be the same for all pages, and not contain a header label. Make it in a reusable fashion and apply it everywhere.
  - All canvas / diagram document panels should have the same mouse pan/zoom control.
  - All canvas / diagram document panels should have the small dot based grid from the area / group view. Make this toggleable in the settings.
- [x] **Projects**
  When running Plicea locally make sure the examples are also available in the new project wizard.
- [x]
  - The navigate up button on the area and group document panel is not influenced by the tweening animations. Can we apply that also to the other places the button is visible? Make it a reusable component.
  - Do the same for the animate/pan/zoom panel. Not impacted by animations and as a reusable component everywhere.
- [ ] **General / User Interface**
  Change all document panel headers in an overlay just like the back/up button and zoom controls.
- [x] **General / User Interface**
  In the spec kit viewer the "Show as text" button has a weird layout - see attached screenshot. Fix it.
- [x]
  Introduce a backend 'tools' folder. Below it, put all backend specific tools logic and content in a dedicated tool folder using the same convention as applied for the frontend.
  In it introduce subfolders for each of the different capabilities that a tool can or must provide.
- [x]
  Improve the collaboration capabilities:
  - Also add collaboration capability to the area / group tools, as well as to the causal loop diagram tool.
  - Make sure the context menu on the causal loop diagram also shows, as currently this is not the case. 
  - Also allow the collaboration to be started on a supported item in the hierarchy. When this is done the collaboration client web page also shows the hierarchy panel, but in it solely the items and subitems that have been selected to be part of the collaboration and have a collaboration capability. Of course also show the parent items in the hierarchy, but at the collaboration client those cannot be interacted with and do not show a document. 
  If in the multi-document collaboration mode the host adds a new item in the hierarchy selected for collaboration, and these items support collaboration then they also appear at the client. Same should be the case for removal.
- [x] **Local installer**
  Check for version updates in github + notification if there is one?
- [x] **Collaboration**
  Also make the collaboration capability available on the project view. i.e. the root node.
- [ ] **General / Collaboration**
  Find a way that the collaboration 'client' view can be either a web client or locally installed client. This needs to be clarified how it works.
- [x] **General / Canvas**
  Make the canvas interactions (drag/select/interact/context menu) and how they are mapped onto the mouse consistent across all canvas/diagram based tools, and make the settings configurable in the settings layers.  Use common defaults on the host and allow the user to override them in the layers.
- [x]
  Add two tools for html and markdown viewing
  Give the HTML and markdown tools collaboration capabilities.
- [x] **Tools**
  - add a spec kit viewer, just like spec kit workflow, call it "github-spec-kit". Make it follow the spec kit workflow MCP user interface available in VS Code. Just fyi - This is a designer tool, not a diagram,  and not a core 'adp' tool, so it should be added to a tool folder under the 'github' folder. 
  - In the settings. Add per tool a dropdown in which the tool version can be selected. By default this should be "latest", but it can also be set to "latest preview", and later on to all versions of the tools available. It of course works again that these settings can be overridden using the layers mechanism.
  Can we combine the tool checkbox and version dropdown in the settings into one line?
- [x] **Markdown and html**
  - Remove the "Collaborate…" button from the header on the document pages of the markdown and html editor. Re-add them as a context menu on those pages.
  - Change the header where the styles can be configured. Give it the normal color + border styles as other headers have, but also make it an overlay so that it is not impacted by any tweening/animations.
  - Search for "Collaborate…", "Rename…", "Move…", "Change Icon…", and any other location where three dots are appended after a menu item or context menu item or action. Remove the dots as that looks very ugly. 
  - Make sure that all menu items and context menu items have the right icon assigned.
- [ ] **General / Architecture**
  - [ ] Folder structure for tools
  - [ ] Backend based Error and warning Validation checks, based on lark grammars.
- [x] **General / Architecture**
  In terms of tools and code structure:
  - Rename the adp tools folder to adp-users, and the admin tools folder to adp-admin.
  - Rename the client folder in the /src/tools to _client - it is a special folder. Same goes for service, which should be called _service.
  - Rename /src/tools/designers to /src/tools/base/designers.
- [x]
  In terms of the open source list:
  - put it under https://plicea.net/docs/open-source/, and update the link in the about dialog and in the documentation webpage.
  - Keep the sections as-is, including the headers, but make all columns across the sections the same width.
- [x] **General / Architecture**
  Improve the repository folder structure:
  - /src/core => should be what the current /src/core contains. 
  - /src/desktop => should be what the current /desktop contains. i.e. the electron version.
  - /src/collaboration-relay => should be what the current /relay contains.
  - /src/container => should be what the current /hosting contains. 

  Make sure that all processes and documentations are also adequately corrected, including tests, CI/CD pipelines, user processes and npm actions. 

  Do this after the whole tool architectural optimizations are done.
- [x]
  Combine the two tools folders from src/client/tools and src/service/tools to src/tools.
  In it recreate the adp folder and then all tool specific folders. However make sure to in each tool folder put also a client and service folder, so it is clear which purpose the files serve. Anything that is shared between the service and the client should go in the root tool folder, and anything that is shared across all tools should go in the /src/service/tools folder.

  Examples are:
  /src/tools/knowledge-causal-loop/service
  /src/tools/knowledge-causal-loop/client

  In the end there should only be one tools folder at /src/tools.
- [x]
  Check out the 'relation' toolbox option on the area/group canvas, and add it to the causal loop diagram for the links there. If code can be reused then move it to a shared / common location. 
  Also check out how "select" is implemented on the scribbles canvas, and apply that to the other canvas documents (including causal loop diagram) as well in the same way. Again move code to a shared/common location if it can be reused.
- [ ] **General / Architecture**
  Scan the solution for architectural inconsistencies:
  - [ ] What are some of the anti-patterns that we use in the codebase?
  - [ ] Walk through the application and make sure that the HTML and JavaScript never throws errors on the developer console.
  - [ ] Are there any god-objects? If so what should we do with them?
  - [ ] Is there code duplication?
- [ ] **General / Architecture**
  UI architecture / code reuse analysis
- [x] **General / Architecture**
  In each of the the tool modules:
  - Rename the client/tool.ts to client/client.ts and service/tool.ts to service/service.ts
  - Move the disk/kind.ts and disk/settings-schema.json to the root of the tool folder.
- [x]
  Add GeoJSON drawing tools to the toolbox related to "adp/data-geojson" and "adp/analysis-map" documents.
  Also allow the map base layer to be configured. i.e. we currently have one but there might be more variants available + the user might want to be able to configure its own source. 

  Also make sure both document kinds can be used in a collaboration.
- [x] **General / Settings**
  In the settings tool panel:
  - Also list the real versions of the tools available, next to the latest and latest preview option.
  - Add locations at which tools can be discovered. This can be local folders, but also remote git repositories.
- [x] **General / Hierarchy**
  In the hierarchy:
  - [ ] In the electron version only: In the filesystem view, add a context menu action on folders and files called "Open in", with submenu items called "Explorer" and "Open in Associated Application". Make the behaviors function how it works in IntelliJ and in Rebased.
  - [ ] When renaming an item in the logical hierarchy, only the name in the corresponding .adp file should be renamed.
  - [ ] Add an additional "Rename file" with which the filename can be corrected.
  - [X] In the filesystem hierarchy add a context menu option called "New", and below it a menu option called "File". for tools that are enabled in the hierarchy also add entries for them.
- [x] **General / Tool**
  In terms of tools:
  - Add system tools for the following IDE capabilities: ide-properties, ide-toolbox, ide-hierarchy, ide-problems, ide-agent, ide-git, ide-commit, ide-collaboration, ide-shell. 
  - Make sure that any interaction from a tool with the IDE goes through one of these tools, and that the dependencies are correctly set. 
  - Make sure that the IDE functionalities that are really a perfect fit for the tools are moved into the tool.
- [x] **General / Hosting**
  When running in the plicea.net hosted instance
  - Add a "Save as" to the filesystem view that allows users to save content to their local filesystem. When done on a folder the whole folder should be saved.
- [ ] **General / Hosting / Online** (processing)
  With regards the online showcase:
  - Rename it to the "online version of Plicea", both in code as well as in the documentation and processes.
  - Make the online Plicea remember what project was last open, and re-open that the next time the user logs in.
- [ ] **General / Hosting / Online**
  In the online version of Plicea:
  - [ ] Make the clone repository work, by fetching the data into the localdb version. When the repository does not yet have a root .adp for the solution-structure, add one automagically.
- [ ] **Tool / Web WYSIWYG mockup**
  Markdown powered UI mockup:

  - [ ] With html snippets. 
  - [ ] With links from ui element to left right descriptions. 
  - [ ] With links to other data types.
- [ ] **Tool / Git** (processing)
  With regards the git functionality:
  - Make the git commit window detect renames and moves.
- [ ] **Tool / Git** (processing)
  With regards the git history panel:
  - Make the icons for the commits ready to push and ready to update with the same diagonal arrows as used in the window header. Also use the same colors.
- [ ] **Tool / Scribbles**
  - [X] With links 
  - [ ] Later cleanup using AI. 
  - [ ] Copy paste of images. Stored as files relative to the sketching.
- [ ] **Tool / Scribbles**
  - [ ] Add grouping/ungrouping
- [x] **Tool / Prompt queue**
  In the prompt queue:
  - When dragging a row to a new location recalculate the vertical height of the impacted rows. Something is off when dragging multi-line rows.
  - In collapsed mode show the header as a label, not as a textbox, i.e. make the header show as a non editable label when it is collapsed. 
  - When dragging rows, show a placeholder to see the impact of the drag.
  - the undo/redo does not seem to work always as it should. Validate thoroughly and fix it at its core.
  - Replace the filter panel by a simple filter popup that appears on both the status and type columns. 
  - Also allow sorting for the status and type columns on the same way. 
  - Store these settings in the corresponding .adp file???
- [ ] **Tool / Prompt queue** (processing)
  In the prompt queue:
  - [ ] the undo/redo does not seem to work always as it should across entries. Validate thoroughly and fix it at its core. i.e. if a line loses focus it's change should be added to the undo/redo stack as with other commands.
  - [ ] Store these settings in the corresponding .adp file???
- [x] **Tool / Spec Kit**
  I like the spec kit viewer, but one layouting item needs improvement. The lines and content as per below should be extended most left and most right - reason is that the other separator lines and content is also aligned this way.
  Also: Make the header where overview, features, tasks and constitution and the likes are placed in an overlay. no other style changes but it should not be tweened in with animations.
- [x] **Tool / Spec Kit**
  - Update the spec kit constitution in the etalii.adp repository. 
  - Update the introduction with the new ADP description given in the last few days. i.e. the one that wires ADP, Plicea and Akmeon together. 
  - Additionally, next to C# also write down the principles we currently use for the typescript development.
- [x] **Tool / Causal loop diagram**
  In the Causal loop diagram tool:
  - A dropdown should allow each loop to be assigned with one of the loops in the diagram. The list of these need to be calculated, which should be done each time a relation is added or removed, and hence also when a node is removed. 
  - When a loop is pressed to be dragged, small dashed, pseudo transparent lines to the center of the relation links should be shown, to indicate how the loop is functioning. When the loop is released, the dashed indicator lines disappear. 
  - A error should be shown when a loop no longer is defined by a continuous set of relations, i.e. when the loop is broken. 
  - A warning should be shown when all relations from a loop do not have the right directionality.
  - A warning should be shown when nodes are not connected to anything. 
  - The 'Flip curve' option should be added to the context menu of a CLD relation.
  - The 'Invert' option should be added to the context menu of a CLD relation.
  - Bring the "Generate visualization" from VS code to Plicea as a menu item in the file and canvas context menu.
- [x] **Tool / Prompt queue**
  in the prompt queue, make the "Next for the agent" and the descriptions 'collapsible' and expandible. i.e. by default only the header should be shown and the rest of the items only available after the line gets expanded.
- [x] **Tool / Spec Kit**
  In the spec kit overview and features tab:

  * [X] the feature box needs a better layout in that the feature 'characters', progress and state need to be aligned to the bottom. Reason is that else they do not line up across feature boxes.
  * [X] By resizing the page available for the overview and feature tabs, it is possible to make the feature boxes smaller, and cause the tasks (N out of M) to be drawn over the feature box border. This should not be the case.
- [x] **Tool / Spec Kit**
  With regards to the spec kit tool:
  * [X] Remove the fading effect on the progress bars.
  * [X] In the feature box, make the progress bar fill the space to the left. Apply the same margin right to the the n out of m numbers.
- [x] **Tool / Causal loop diagram**
  In the Causal loop diagram tool:
  - Make the errors and warnings not show up as a notification, but rather show them in the "problems" panel.
- [x] **Tool / Causal loop diagram**
  Add an additional tool for the causal loop diagram. 

  - call it knowledge-causal-loop-visualization. 
  - Make it show up as the "Visualize" toggle button right of the "Text" and "Diagram" buttons.
- [x] **Tool / Causal loop diagram**
  For the causal loop diagram:
  - For the "Visualize" tool, move the "Save as a page" button one header line up - in the same header as the breadcrumbs are. Remove the header row where the button currently is in.
- [x] **Support / FAQ**
  Add Frequently asked questions entries for the following questions:
  - How can I work with Github Spec Kit?
  - How can Plicea help me in managing LLM chat prompts?
  - How can I collaborate with others on content managed by Plicea?
  - How can LLM/agentic capabilities be used in Plicea?

  Add screenshots + make the FAQ segment collapsible and searchable. 
  Also add a "Installation" chapter to the documentation and make sure it covers both the desktop client, service installation as well as how to get both through winget.
- [x] **Support / Examples**
  Add the field service app example project in all its richness. Also add it as an example just like the atlas and smart energy ones.
- [x] **Tool / Prompt queue**
  In the prompt queue, keep everything as-is, only the view of the text of a prompt should be visualized as markdown. However, it's persistence should be compliant with the markdown nesting as is currently happening.
- [x] **Tool / Prompt queue**
  For the prompt queue:
  - Remove the filter capabilities and replace it with a header that has three tabs: "All", "Prepared", "Processing", "Processed". 
  - Still allow for searching as per before.
  - Make it possible to resize the Type column.
- [x] **Tool / Collaboration**
  In terms of the collaboration:
  - When a multi-file collaboration is started also show the avatar icon next to the entry in the hierarchy. i.e. people need to see where other people are looking at. 
  - When in multi-file collaboration a person is being followed, and this person switches to another document, then the person that follows should also navigate there.
- [x] **General / User Interface**
  On Windows, the dropdowns (for example in the property grid), have the wrong style.
  - Investigate and reproduce it. Find the root cause and fix it in a way that it is fixed everywhere.
  - The dropdowns in the property grid are styled incorrectly when run on windows. They have a white background with a light-gray text which is difficult to read. Make the style of dropdowns fit with the rest of the application and make it applied everywhere where simple dropdowns are used.
- [x] **General / User Interface**
  On Windows, the dropdowns (for example in the property grid), have the wrong style:
  - Make the style a bit more like the IntelliJ style, as per attached screenshot
- [x] **Tool / Causal loop diagram**
  Improve the causal loop diagram using the following:

  - Per variable there should be a variable property called "Inspection". It should be a dropdown with four options: "Neutral", "Full is better", "Empty is better" and "Middle is better". 
  - To use this, the visualization should have a new heatmap option called "Inspection". In it the values of the variable should be converted into a color value for the variable, ranging from green, through orange, to red.  
  - When the variable is better (i.e. either empty/middle/full), the simulation variable color should transition to green. 
  - When the variable is worse (i.e. the opposite of empty/full or empty/full when it should be in the middle), it should be red. 
  - The transition between this should be red.
  - Neutral variables should be shown in blue, with no change.

  In the property grid for the causal loop diagram canvas:
  - There is an "External pressure" section in which the originating variables (i.e. variables only with outputs and without any inputs).
  - In the property grid, each external pressure variable is represented by a slider and a variable that presents the initial value. Each variable value can range from 0 to 1, with increments of 0.05, default is at 0.5.
  - These variables are stored, and also used to initialize the variables in the visualization view. 

  In the property grid for the causal loop diagram canvase:
  - In a new section called "Scenarios", the user should be able to add/remove/rename and select scenarios.
  - When a scenario is selected the user can change variables, which are then stored per scenario as overwrites of the default values. Only when the "None" scenario is selected the values will be stored in the causal loop diagram. 
  - The scenarios are also selectable in the dropdown of the generated visualization, as per the attached file. 
  - When a scenario is selected, a factor can also be configured per variable (how it is used is also visible in the attached file). For this the property grid should be extended with a 'Impact' property, which values from -10x, -5x, -3x -2x, 1, +2x, +3x, +5x, +10x. These will be changed using a + button on the right and a - button on the left of the value label.

  Do not commit the code, do not change anything outside of the CLD diagram tool. Just create the changes and tell me in which work tree you are doing so.
- [x] **Tool / Causal loop diagram**
  The loop diagrams on themselves are fine. 

  There are two things left wrt when working with an agent to create or modify a causal loop diagram:

  * Quite often the agent does not change the diagram and finishes without a response.
  * When changing/reviewing a causal loop diagram the agent occasionally complains that it tries to invoke a tool action without a document ID. This is wrong and should be enforced, ideally for all tool arguments.
- [x] **Tool / Causal loop diagram**
  In the Causal loop visualization diagram tool:
  - Do not show loops when no loop is assigned. Only show the ones that the user explicitly configured.
- [x] **Tool / Mind map**
  In the mind map tool:
  - Make it possible for nodes to be moved to different parents. 
  - Allow for the agent to interact with the diagram in a similar way how it is implemented for the causal loop diagram.
- [x] **Tool / GIS**
  Make it possible to override the default map layer per map document.
- [x] **Tool / GIS**
  Only the openstreet map layers have the zoom control overlay in the bottom right of the map canvas. It should be added to all layers.
- [x] **General / Settings**
  Related to the settings:

  - Change the descriptive texts into a tooltip that shows when the user hovers over an icon
- [x] **Tool / Timeline**
  Implement the timeline diagram tool as per the implementations found in the VS Code and standalone instance. However use the styling as per Plicea, especially with how the mind map is implemented
- [x] **Tool / Dependency graph**
  Implement the dependency graph diagram tool as per the implementations found in the VS Code and standalone instance. However use the styling as per Plicea, especially with how the mind map is implemented
- [x] **General / Consistency**
  Apply the following using a sonnet model:

  - There are menu items called "Accepted Tools...". Find everywhere menu items have multi-dots at the end and remove them. Also remember this for future implementations as we do not want them anywhere.
  - Make the settings panel resizable. Take the current size as the minimum.
- [x] **AI / Agents**
  Add a logging MCP tool function that the agent is required to call to validate if a file download is ok or not. Make sure the function is configured if the web fetch checkbox is active, and make that method always return true
- [x] **AI / Agents**
  Change the logging MCP tool function related to validate if a file download is ok or not:
  - Make it return the URL that was requested + the text that the URL is approved.
  - Add a override with which a bulk of URL's can be validated.
  - Also rename the methods and call them the method web_fetch_validate.
- [x] **AI / Agents**
  Add import methods that the agent can use to bulk import data. Add it for the geojson tool, knowledge designer, mindmap, timeline and dependency graph.
- [x] **Delivery / Winget**
  Can you also create non-preview release on winget for EtAlii.Adp.Plicea.Desktop and EtAlii.Adp.Plicea.Service?
- [x] **Delivery / Npm**
  add a publish for distribution using NPM.

  - package names should be etalii/adp-plicea-service
  - package names should be etalii/adp-plicea-desktop

  and

  - package names should be etalii/plicea 

  as a proxy for the etalii/adp-plicea-desktop.
- [x] **Support / Examples**
  in the etalii.adp repository, add a "Package dependency" knowledge-dependency-graph of all packages and core components. Add it in a way that it can be viewed by Plicea, i.e. in the right file format and with the .adp configured correctly.
- [x] **General / User Interface**
  make sure all tab pages have the same looks and feel.

  Especially the blue selection border. Take the 'documents header' variant, centralize its style and looks and apply it everywhere.

  Remember for future situations to use this centralized version.
- [ ] **General / User Interface** (processing)
  Make the update button variants in the top header solid green instead of blue.
- [x] **General / User Interface**
  Make the canvas interactions (drag/select/interact/context menu) and how they are mapped onto the mouse consistent across all canvas/diagram based tools, and make the settings configurable in the settings layers. Use common defaults on the host and allow the user to override them in the layers.
- [x] **General / Architecture**
  Add a capability to remember in which documents (plural!) a specific id is used. 
  - [X] There is a centralized service with a cache that remembers in which documents each element is used. 
  - [X] This cache is persisted on disk but in a way that it is not part of the git repository. 
  - [X] This cache is project specific. 
  - [X] A id can live in multiple locations. 
  - [X] There is an event messaging system that signals updates of an item to all the tools documents that have the ID. The related tool will then also update the related document. 

  With this, add the ability to "Link" items from different documents together.
  - [X] Add a context menu item on the items on all of the diagrams called "Link". => It shows a popup in which all items of the whole project can be searched using a textbox and "grouped" listbox. 
  - [X] In the popup the grouping is done per document, and below it the hierarchical path of the individual elements is shown. 
  - [X] The list also shows a small (link) icon if or not an item is already a linked item - i.e. if it is available in the cache. 
  - [X] When the user selects an element from the list and the names differ, then he has a radio-button option to select the name for the combined item. 
  - [X] If he then presses the "Link" button both items are combined together. if one of the items was already in the cache then that ID is used, else the ID of the targeted document. 
  - [X] Also add a main menu item Edit => Link => "Find potential duplicates". It shows a similar popup but where non-linked items are grouped by name. Of course this popup dialog can also be filtered, and when the user selects a few items they can be linked together. The style and UX of the two dialogs should be similar.
- [x] **Tool / Cascading Dependency Graph**
  Add a new tool called "Cascading Dependency Graph".

  - It is a cyclic, directional graph with (rounded) box based elements. 
  - The content of the box has the name and a large circular "state" area. Vertically the state is above the name label, but together they are centered vertically and horizontally.  
  - Per element two specific % values can be configured called "Knockout threshold" and "Warning threshold". Both should be configurable in the property grid using a slider based input. The Warning however is not mandatory and can also be set to "None". The "Knockout" one has a default value of 75%.
  - When the values or relations of the diagram change the status of each element is re-calculated and expressed as the color of the state circle (green/yellow/red). 
  - The calculation is simple, % of inputs for an item that are red, with all inputs for an item being equal to 100%. 
  - There is one more value that needs to be stored per item: "Critical" (boolean). This is a toggle in the property grid, and also gets toggled when the user presses the State circle. When it is true the knockout value changes to 100% which automatically means that the state is always red.  
  - Information should be stored as part of the yaml file. Build a Lark grammar to parse and validate it. 

  Make sure that this diagram also can be used in collaboration setups and by the AI. 
  Also register this diagram at the ADP site.
- [x] **Tool / Libs**
  Related to tools/libraries:

  - Convert the two libraries found at src/tools/adp-users/_lib into two tools.
  - Make the other tools that depend on the libraries depend on those two tools in the way how the whole tool dependency/consumption chain is envisioned. 
  - Remember that external libraries need to be packages as tools as else they cannot be consumed the right way.
- [x] **Tool / GIS / NVG**
  Implement a new tool called "NATO Vector Graphics data" with as tool id "data-gis-nvg" using a spec kit specification.

  * On disk it is a XML that adheres to the NVG specification. 
  * Find the XSD to validate it - validate on changes and show errors in the problems view. 
  * Make the NVG schema version selectable in the property grid - store the version in the .adp file. 
  * Make the library mil-sym-ts (from https://github.com/missioncommand/mil-sym-ts) available as a tool and use it to visualize the NVG data.
  * Make it possible to select a base layer. 
  * Make collaboration and AI interactions possible. 
  * Add an example to the atlas showcase. 
  * Rename the "data-geojson" tool to "data-gis-geojson"
- [x] **General / User Interface**
  - [X] In the prompt queue, make sure the counts in the All / prepared / processing / processed tabs are vertically correctly aligned with the header. i.e. their bottoms should be at the same height.
  - [X] Check the dropdowns of the application and make sure the arrow and the text are correctly centered vertically. Also wherever possible try to reuse styles to make this consistent.
- [x] **Tool / Settings**
  make tools also have settings panels. They show up under each tool line in the settings panel, and are by default collapsed. i.e. the tool line is collapsed but can be expanded if the tool provides a settings panel. Stored settings are again layered.

  Implement one for the "NATO Vector Graphics data" tool with which the symbol set can be selected. By default take the letter based variant, and allow switching to the numeric version (use the correct names).
- [x] **Tool / GIS / NVG**
  * [X] Change the NATO Vector Graphics examples to use APP6B instead of D. Also change the content accordingly.
  * [X] Do a investigation of mil-sym-ts and https://map.army and use it to improve the NATO Vector Graphics toolbox. Be able to place both single-point units in all of its flavors but also the more complex multi-point ones. Also facilitate formations, equipment and installations, tactical graphics, function specific symbols and METOC. 
  * [X] Improve the property grid to work with all different aspects of the APP6B or ABB6D symbology like coding scheme, affiliation, battle dimension, status, Function ID, Symbol Modifier, Country Code and Order of Battle. 
  * [X] Add a symbol/tactical graphic search option to the toolbox. 
  * [X] Rethink the current symbol related properties and if it is possible make the aspects drop downs with a search box, and use mil-sym-ts for the lookups / validation.
- [ ] **Tool / GIS / NVG** (processing)
  Related to the NATO Vector Graphics data tool:

  * [X] Pressing somewhere on the map should also allow for a deselect. The property grid should then show the properties of the document again.
  * [X] There is no need to show the "Standard" property for items. 
  * [X] When a document is configured for a specific symbol type. for example APP6B, then it should not be possible to add symbols in the APP6D version. Vice versa the same. Also as we have APP6B as default correct all example data to have APP6B data. 
  * [X] The function ID dropdown looks weird - see screenshot
  * [X] Drop the "Symbol" dropdown property as it is captured by the other properties.
  * [X] Move the "Code" property to the top of the "Symbol" section, drop the app6b or app6b prefix.
  * [X] When dragging and dropping an element from the toolbox onto the map it does not get placed on the position where it got dragged to. 
  * [X] When dragging and dropping tactical graphics make them smaller and more fitting to their original values. It feels like the scale corrupts their layout. 
  * [X] Make it that single point symbols can be dragged on the map as well as being placed by a click, but multi-point symbols and graphics cannot be dragged and need to be drawn using multi-point click actions. with the right click ending the drawing. 
  * [X] Changing the affiliation of a (tactical) graphic should also change the color of how it is visualized.
  * [ ] I am missing a lot of area related visualizations in terms of minefields etc. https://map.army shows a lot of them, and also in a way that they have vector content presented inside of them. Do a search on mil-sym-ts as well as map.army and add anything that is missing. 
  * [ ] Replace the modifiers property with dedicated properties for all the individual modifier options. For example: Speed, Course, Date & Time, Quantity of Equipment, Type, Staff comments, Altitude/Depth, Additional Information, Designation of unit / subunit, and any other modifiers. Select the correct input fields.
- [ ] **Tool / GIS / NVG** (processing)
  In placing single and multi-point symbols there are still some thing that need to be corrected:

  * [X] Get rid of the "Symbols" section in the toolbox. It is wrong. 
  * [ ] When I select a symbol (single or multi-point) for placement on the map that unit is not selected in the toolbox.
  * [ ] When placing either a single-point or multi-point symbol on the map by both click-placing and drag placing the unit gets positions a specific distance above where the mouse is.
  * [ ] Placing multi-point symbols like for example the main attack arrow is teadiously difficult. Does mil-sym-ts not provide any assistance or documented guidance on this or something? 
  * [X] At smaller screen space for the toolbox panel two section headers that become spread over two lines start to interfere. See screenshot). Can we use some kind of HTML/CSS 'three-dots' ... word replacement when the section header becomes too long? apply universally to toolbox section headers, not only to this NVG  toolbox.
- [x] **Tool / GIS / NVG**
  * [X] The dropdown lists that have a search box do in the NVG property grid have the wrong z-order as they fall behind the other panels (see screenshot 1).
  * [X] After some symbol draw actions the vertical offset is back in that the symbol is drawn a bit above the mouse position. This is a more chronical issue as there are other elements that also get drawn incorrectly (see screenshot 2 and 3)
  * [X] The property grid course modifier should be represented as a slider with a range from 0 to 360. 
  * [X] Add the unit indicator to the course and speed boxes (degrees symbol and KM/H). Also make the speed property 
  * [X] When a course is set the c modifier should be added, through which the symbol acquires a directional arrow (this is part of the mil-sym-ts library by adding a C:180 modifier or something similar. 
  * [X] For whatever reason the friendly symbols and tactical graphics are not drawn using the correct #80E0FF blueish color but using more greenish color. I have the feeling that this value is embedded in the SVG data. Please investigate and correct. 
  * [X] Move the multi-point drawing hint to the bottom left of the canvas. 
  * [X] Do not show it automatically but make it dependent on a tool specific setting on the settings panel. 
  * [X] Make the symbol size also configurable in the tool settings panel. 
  * [X] The property grid jumps each time when a value has been entered/changed. this is annoying.
- [x] **Tool / Arts / Music**
  Add a specification for a new tool called Music Engraving Designer. Id is "arts-music-engraving". 
  - [X] It should be a designer that visualizes sheets of notes, as per how Lilypond and other tools visualize musical information. 
  - [X] Format of storage is in lilypond (.ly) files, so create a lark grammar to work with those.
  - [X] Find open source lilypond examples (also expansive ones) and add them as examples to the atlas example. 
  - [X] Make it possible for the user to view and edit musical compositions, using the property grid and the toolbox.
  - [X] Make sure the visual representation is sound. Validate it from other sources. also for multi-file, multi-instrument and multi-sheet compositions.
- [x] **General / User Interface**
  In both the Explorer and Commit treeviews the labels behind the elements are not correctly aligned with the text of the name label.
- [ ] **Tool / GIS  / OSM / Overpass** (processing)
  Add a new tool with the id "data-gis-osm-overpass", it has no user interface nor document, but solely provides functions to the agent with which it can query the open street map overpass API.

  In the settings add the option for the user to configure multiple overpass URL's. Include as defaults:

  https://overpass-api.de/api/interpreter
  https://overpass.private.coffee/api/interpreter

  add a few more.

  Also make it possible to configure the user agent, and per entry also any token / additional parameters. And make it possible to change the order.

  the function wraps the logic of invoking the overpass endpoints and finding one that works. Only if no endpoint works will the function return an error.

  Make it clear in the function description that this is the only way that an agent should query OSM overpass data.
- [ ] **General / Tool Architecture** (processing)
  - Check if the "13 tools can't be removed at all" are classified as system
  - Investigate "Some items vanish from the Explorer.": What is the root cause?
  - Explain what you mean with and find out why "Two tools go missing without any error"
- [ ] **General / Tool Architecture** (processing)
  After adding the missing dependency check run the tests again but then in a order that makes sure dependencies are honored. i.e. a tool cannot be removed when another tool depends on it. then there need to be two test, one with the dependent tool removed and one with both removed.

  Classify and investigate all deviations and provide me with thorough advice on how we can resolve the final errors in this.
- [ ] **General / Examples** (processing)
  Change all tools in a way that when a document for them is being added by the agent it is an empty document. The base structure should still be there but no more items.

  For me this means that in each of the tool starter.ts file there are two function versions:

  newEmptyFile()
  newExampleFile()

  instead of the now starter() method.
- [ ] **Tool / Gartner** (processing)
  Give the "Gartner hype cycle graph" the id "gartner-hype-cycle-graph" and put it into the /src/tools/external/gartner-hype-cycle-graph folder.
  Also rename "Technology radar" to "Gartner Technology radar" with id "gartner-technology-radar" and also move it into /src/tools/external/gartner-technology-radar.
- [ ] **Tool / Chemistry** (processing)
  Add a tool called "Chemistry Structural formula Designer" with as id "chemistry-structural-formulas".
  It should store the data in .cml files (Chemical Markup Language), have editing capabilities using the toolbox and property designer and also have agentic support, undo/redu and can be used collaborative.

  Look up structural formula tools like XDrawChem, JChemPaint, Molsketch and more for inspiration on how to assist the user best in designing the formulas.

  Also add examples to the atlas showcase.
- [x] **Tool / Knowledge Designer**
  Replace the knowledge-base with the knowledge-designer. remove the first completely from the codebase. Also make sure that the examples are corrected and the documentation is made up to date.
- [ ] **Tool / Sankey** (processing)
  Add a new tool called "Sankey diagram", with as id "process-sankey".
  Take a look at how it is done in the standalone designer (other git repo). 

  Make it work with undo/redo, editing using toolbox and property grid, collaboration and the agent.

  Add examples, add this plicea tool also to the akmeon repository, including a screenshot.
- [x] **Tool / Hierarchical Requirement Designer**
  take the hierarchical requirement designer from the standalone IDE (in the other repo), info here: https://akmeon.net/tools/etalii/hierarchical-requirement/

  Replace the Hierarchy requirements tool in plicea with the Hierarchical Requirement Designer, with as id "requirements-hierarchical-designer".

  Add collaboration, linking, agentic, editing (identical layouting and interactions as to how it worked in the standalone IDE) + make sure that the persistence is done the same as well.

  Also add the right examples (same files as per the standalone IDE).
- [ ] **Tool / Hierarchical Requirement Designer** (processing)
  Improve the hierarchical requirement designer:

  * Change the color of the gray groups to the normal background, but make sure the borders are fine in relation to the children and rest of the components.
  * Move the requirement breadcrumbs to one row header higher after the file breadcrumbs. 
  * Fix the margins/paddings left, bottom, right of the panel. they look ugly.
  * Move the "N of M requirements" and "N requirements" tag to the bottom footer row. 
  * Move the filter option buttons into the same unified breadcrumb header row, but make it more compact and work with popup panels.
- [ ] **Tool / .NET Packages**
  * For .NET also add a tool called a .NET Package Management that can be made available on Directory.Packages.props. Check out how packages got visualized in Jetbrains Rider and replicate that.
- [ ] **Tool / Rust**
  - implement a rust solution and project setup, just like we have for Node.JS/typescript and .NET.
- [ ] **General / Code quality**
  * at 03:00, run another sonarqube scan, and create a report as per before.
- [ ] **General / Settings**
  - using File => Settings and then switching to the tool panel are both really slow. Why?
  - After removing/adding a tool and then using the reload button the list of tools should also be updated.
- [ ] **General / Settings / Tools**
  - When hovering over the name of the tool in the settings page, show the tool id in the tooltip.
- [ ] **General / Settings / Tools**
  - Add the wait cursor to the reload button.
  - When unloading a tool, before doing so also close the documents that are using the tool.
  - wrt your last remark: this unload/reload should also work for the npm run application, which is the electron/desktop build.
  The overpass tool does not have a version number. Make it consistent.
- [ ] **Advertisement / Tool / Target Audience Graph** (processing)
  Create a video that teases the viewers with how easy it can be made to define, model and maintain target audience persona's for a set of products.
  The target audience for the video are marketing people, including online/video/adds marketing. 

  Investigate the target audience, and build an example for a company that works with online advertisement. Compare it how the with how the persona's are traditionally written down (in a PDF form or something similar, not dynamic and prone to become stale) 

  Also:
  - build a short + thumbnails that are exiting and invite the viewers to start using plicea. 
  - Make sure plicea.net is pronounced correctly.
  - Use the HPC methodology:
    Hook
    - Intriguing
    - Trigger questions at target audience.
    Progression
    - Meet the expectations set in the intro.
    - Show the adventure.
    Climax
    - Make sure there is a climax towards the end.
    - Call to Action

  Also:
  - Make shorts always fast paced & attention grabbing
  - No pauses in the shorts.
  - Ensure constantly moving videos/images
  - Apply quick and upbeat music
  - Add captions, but not too much.
  - Call to action is to invite users to try the concept in Plicea, to be found on plicea.net.
