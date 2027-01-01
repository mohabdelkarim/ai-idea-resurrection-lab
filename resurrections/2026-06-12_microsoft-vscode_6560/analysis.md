<!-- STATUS -->
> [!WARNING]
> **Upstream status:** [closed as not planned](https://github.com/microsoft/vscode/issues/6560) on 2022-12-06.
>
> **Archived.** Written by an LLM from memory, without source checks. Claims, versions, scores and designs below may be wrong.
<!-- /STATUS -->

# Analysis: Allow to open different windows with different permissions

> Allow users to open different windows with different permissions in VSCode.

**Why it will work now:** The Electron framework's improved support for elevated privileges and VSCode's extension model make this feature feasible in 2026.

---

## Why It Died

The issue was abandoned due to lack of clear requirements and potential security implications. The VSCode team might have been hesitant to implement a feature that could be used for malicious purposes. Additionally, the team might have been focused on other priorities, such as improving the editor's core functionality. The issue was labeled as 'out-of-scope' and 'under-discussion', indicating that it was not a priority at the time.

## Why 2026 Changes Everything

With the introduction of VSCode's extension model and the ability to run extensions in isolated contexts, it's now possible to implement a feature that allows different windows with different permissions. The Electron framework, which VSCode is built on, has also improved its support for running applications with elevated privileges. Furthermore, the increasing adoption of security-focused extensions and the need for more fine-grained control over permissions make this feature more feasible and relevant.

## Modern Architecture

To implement this feature, we can leverage VSCode's existing extension model and create a new extension that provides a 'Run as Administrator' command. This command would use the Electron framework's support for elevated privileges to launch a new instance of VSCode with administrator rights. We can also use VSCode's API to communicate between the two instances and ensure that the administrator instance has the necessary permissions to perform the required actions. The feature would require careful consideration of security implications and proper error handling.

---

## Resurrection Score

| Metric | Value |
|--------|-------|
| 💥 Impact Score | 7/10 |
| ⏱️ Effort Estimate | ~100 hours |
| 🏷️ Tech Tags | vscode, typescript, electron |
| 💀 Year Abandoned | 2016 |
| 🔬 Has PoC | No |
| 📋 Has RFC | Yes |

---

*Written by an LLM.*
