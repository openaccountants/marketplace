# OpenAccountants for Claude

Ask about an accounting entry, business or personal tax, VAT and sales tax, payroll, filing deadlines or bank imports. Include the country and period when known. Claude can choose one of six workflows from your question. A separate Guide finder covers availability and reviewer questions.

## Install

In Claude, open **Explore → Plugins → Add → Upload plugin** and select the plugin ZIP from [Releases](https://github.com/openaccountants/marketplace/releases). Choose the workflows-only ZIP if you already use the OpenAccountants connector, or the full plugin to include the server. Enable the plugin and follow any connection prompts.

The full plugin includes the commands below. The workflows-only download contains just the six workflows for your existing connector. Install one edition.

In Claude Code run these commands.

```bash
claude plugin marketplace add openaccountants/marketplace
claude plugin install openaccountants@OpenAccountants
```

Try “How should a UK company account for annual insurance paid upfront?” or “Do I charge VAT when I invoice a business abroad?” You can also use `/openaccountants:start` for a question and `/openaccountants:skills` to find Guides.

## Scope and data

OpenAccountants supplies research material. Claude prepares draft explanations and working papers. The remote server at https://www.openaccountants.com/api/mcp receives lookup arguments, including short topic summaries, jurisdiction and applicable period. Supported calculators receive relevant numerical inputs and return formula results. Requested EU VAT number checks send the number to VIES. Avoid putting private identifiers or unnecessary personal information in a request.

Each Guide’s approval applies only to its content. No licensed professional provides an individual opinion through the automated workflows. They do not file returns, post entries, move money or engage an accountant. Have a qualified professional check the case before relying on a draft for filing or another regulated decision.

The optional `/openaccountants:review` command can send a working paper, jurisdiction, scenario and contact email to OpenAccountants after explicit confirmation. Any professional service requires a separate agreement with the professional on scope and fee.

[Privacy](https://www.openaccountants.com/privacy) · [Terms](https://www.openaccountants.com/terms) · [Support](https://www.openaccountants.com/contact)

The plugin is distributed under the MIT license. The [Guide library](https://github.com/openaccountants/openaccountants) has its own licensing terms.
