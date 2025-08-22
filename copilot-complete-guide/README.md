# copilot-complete-guide

Code and notes from [GitHub Copilot Complete Guide for Developers](https://subscription.packtpub.com/video/data/9781806380695)

## Day 1: Foundations and inline Copilot

### Inline code: Code completion: Hotkeys

- `Alt + [` and `Alt + ]`: toggle between suggestions

During **autocomplete**, you can press `Alt + [` and `Alt + ]` to **toggle** between different suggestions.

If not working, maybe they are some conflicting Keybindings:

Another extension or a custom keybinding might be overriding the default `Alt + [` shortcut.

**Troubleshooting**: Use the "Developer: Toggle Keyboard Shortcuts Troubleshooting" command (accessible via the Command Palette, Ctrl+Shift+P). This will open the Output panel and log dispatched keyboard shortcuts, allowing you to see what VS Code detects when you press `Alt + [` and what command is being invoked. You can then identify and modify or remove the conflicting keybinding in your `keybindings.json` file.

- `Alt + \`: force autocomplete

Sometimes when autocomplete is not showing up, you can force show it.

- `Ctrl + I`: open/close the "Ask" prompt for the current line (or highlighted code).

### Inline code: Inline code actions

**Highlight** snipped of code -> **Right click** -> Context menu shows with multiple options.

- **Explain**: Gives explanations about the highlighted code in the *chat window*.

You can have additional conversations in the chat window asking questions. Example: "can you summarize as a table?", "create a table with examples to summarize", etc.

That can produce *great documentation*!

- **Fix**: Gives an inline suggestion to fix the highlighted code

It waits for you to accept the suggested changes. If it is related to terminal command, it provides "run in terminal" icon.

If the code is correct, it will say it is correct and may *suggest refactoring*.

We could ask in the inline chat to *refactor*: "extract into helper functions".

- **Review**: Reviews for syntax or logical errors

This can lbe used to review code. It also looks in comments and for logical errors.

- **Generate tests**: Generate unit tests

It creates a file with the unit tests. We can also highlight + "Fix" and ask to change/refactor the tests. For example: "Add tests for negative values".

- **Generate docs**: Generate documentation

Inside the code file it generates code documentation. Highlight the entire file to generate for the file. Highlight a function to generate documentation for the function. Highlight block of code to generate documentation for that block of code. Or generate documentation for one single line.

- `Ctrl + I`: Open the inline chat for the current line / highlighted code and you can ask questions, ask to fix, ask to write unit tests, etc.

We can ask more complex things like: "I get a weird error on pandas not beign able to find a column. What's going on, let's fix.".

We can also click on "view in chat" to get better preview in the chat window.

We can even open a new empty document, press `Ctrl + I` and ask "Can you implement a script to fetch Bitcoin". Then: "Can you handle errors?", "Can you document?", "Can you generate unit tests?", etc. You can even say "Can you write a function to fetch the current temperature using Rust?".

## Day 2: Copilot Chat
