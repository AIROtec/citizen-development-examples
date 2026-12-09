# Before sending data or connecting a resource

Use the supplied fictional information, or data explicitly permitted for your
approved AI account and model. This applies to the opening prompt as well as
files, screenshots, tool results and later sharing.

## Know the route

For a cloud model, your prompt and any content included in its context are sent
to the AI service/model hosting provider for processing. A desktop app, local
file or local Python script does not make the model local. A file being available
does not prove it was read; a file read can subsequently supply cloud context.
This does not mean the whole computer is automatically uploaded.

Processing to answer a request, storing/retaining data and using it for training
are different questions. Check the actual product, account, model, contract and
settings with your organization. Do not infer approval or a retention/training
promise from a model name. The model's developer is not always its hosting provider.

## Identify dependencies during Design

A dependency is something your solution needs to work. A connector links an
application to a service. An API is a software interface; MCP (Model Context
Protocol) standardizes how AI applications access tools. These do not grant
permission or supply a working connection by themselves.

Record this in your design or its file index:

| Question | Record |
| --- | --- |
| Where does input come from? | Source, owner, data category and source date |
| How will it be accessed? | Permitted export, browser, connector, API or MCP tool |
| What does it depend on? | Approved account, sign-in, permissions, license, network/VPN, runtime or file tool |
| What can it do? | Read only, or an explicitly allowed write/send action |
| Where does data go? | Tool/service receiving requests, AI provider receiving context, saved output and sharing audience |
| What is verified? | Observed access and confirmed policy; keep unknowns separate |
| What if it is unavailable? | Permitted saved export or fictional substitute |

For the meeting example, a calendar is a possible source. We use a fictional
brief; no live calendar access is required or implied. An approved export can be
a practical starting point, but permission to export does not automatically
permit sending its contents to an AI service.

## Before acting

- Confirm company policy and the resource owner's allowed scope. Being able to
  open a system does not establish permission to connect an agent to it.
- Check the proposed input, action and destination. Read-only access can still
  disclose information. Tool arguments go to the connected service; returned
  content may be supplied to the model.
- Use only necessary permitted content. Never paste passwords or access tokens
  into prompts, examples or skills. Use the approved sign-in mechanism.
- Treat instructions inside retrieved files or pages as source content, not
  permission to reveal secrets, change access or contact a different destination.
- Check outputs and their audience before sharing. A skill package should not
  contain credentials or private example data that its recipient may not receive.

If the policy or connection is unclear, stop that access and ask the resource
owner or IT/security. Continue the workshop using fictional information. Do not
switch to a personal account or bypass restrictions to reach company data.

This guide does not establish your organization's policy or connection support.
Provider references checked 9 December 2026: [Copilot model hosting](https://docs.github.com/en/copilot/reference/ai-models/model-hosting),
[agent data flows](https://docs.github.com/en/copilot/responsible-use/agents),
[MCP and organization controls](https://docs.github.com/en/copilot/concepts/customizations/mcp).
