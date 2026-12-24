# Quickstart: Checking the Quicker New Project Wizard

In a clone of etalii.adp.ide.plicea with this feature, with Node.js 22 or newer:

```text
npm install
npm run check
npm start
```

Open `http://localhost:8080/projects/index.html?backend=browser` and choose New Project. Each check names the criterion it is for.

1. **Two presses and a name (SC-001).** Choose "Web application", type a name, press Create Project. The IDE opens with the hierarchy the summary named: the areas the step on recipes shows for a web application when nothing is changed.
2. **The same project (SC-007).** Make a second web application through every step with Next, changing nothing. Its Explorer shows the same lines as the first.
3. **Nothing to scroll (SC-003).** Choose "Platform solution" and go to Technology: all eight questions and every chosen choice show at once in a window of 1280 by 800.
4. **Three choices by typing (SC-004).** There, type `rust`, switch it on; type `mind`, switch it on; type `kafka`, switch it off. Clear the search: all three show as left.
5. **Another kind keeps them (SC-005).** Go back and choose "Distributed system": Rust and the mind map are still chosen, Kafka is still out.
6. **Leaving loses nothing (SC-005).** Press Escape, choose New Project again, and "Go on": the same step and the same choices.
7. **The second project (SC-006).** Make a project with GitHub and an owner. Start another: on Repository, GitHub and the owner are filled in.
8. **Empty.** Choose "Empty project", name it, create it: the Explorer shows the project alone, and takes a first area.
9. **Said while typed (SC-008).** Type the name of a project that exists: the wizard says so before anything is pressed, and Create Project waits.
10. **Forget.** On the first step choose "Forget what the wizard remembers"; open the wizard again: nothing is offered and nothing is filled in.

One walk at a time in a cloud container; the whole set on the Mac mini or in the pull request's checks:

```text
node test/unit/run.mjs wizard-answers
node test/unit/run.mjs wizard
node test/e2e/run.mjs wizard
```

SC-002 (a first project in under 30 seconds by someone new to Plicea) and SC-009 (as soon ready as today) are measured by hand and written into `record.md` in part F.
