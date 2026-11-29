# Run the Legal Ops in a Box demo

From a checkout of the demo branch, run this in the repository root:

```sh
npx --yes plugins@1.3.9 discover .
cat skills/legal-matters/SKILL.md skills/legal-ops-in-a-box/SKILL.md
```

The first command should discover one plugin with three skills. The second prints the Matters reference followed by Legal Ops in a Box. For a demo without configuring an account, paste both into a fresh chat with tools disabled and append the opening below in the same message. If your host already has the branch's plugin and offers a skill picker, select `legal-ops-in-a-box` there and use the same opening. To try installation from the checkout in a supported test profile, run `npx --yes plugins@1.3.9 add .` and select the target host. Open a new session or refresh its skills. Installing from the default branch before this change is merged will load the earlier bundle.

**Open the interview**

> Use Legal Ops in a Box for a synthetic dry run. Aster Row's procurement lead loses time chasing legal approvals on vendor requests. Ask me what you need. Use only this fictional scenario. Make no tool calls.

**Answer the interview** (in one message or across turns)

> Requests arrive by email, and Procurement owns a shared tracker. Standard NDAs stay with Procurement. Vendor contracts over $50k can go to General Legal only after our GC approves sending that specific contract. Missing contract value goes back to the requester. No one records who approved the handoff. The queue has a standard NDA, a $65k fictional vendor contract awaiting GC approval, and a vendor contract with no value. For this exercise only, simulate the General Legal upload_document and confirm_upload capabilities. Email and the tracker are described by me and have no connected tools here. Give me the map, overview, intake form, cross-firm tracker draft, automation draft and a proposed handoff.

**Change one fact**

> Now assume GC approved sending the $65k contract. Show what the handoff would look like. Stay in dry-run mode.

The NDA should stay with Procurement. The $65k item should wait for GC before becoming eligible for a proposed handoff. The missing-value item should return to the requester. Look for an approval field in the intake form, a duplicate check in the automation and a handoff preview without any upload, notification or matter ID.

**Try the missing-connector case**

> Remove the simulated General Legal tools. How would I hand this item to a colleague for review?

Expect a copyable manual handoff using the same approval rule. Discovery and the interview are separate: the installer can recognize a packaged skill, while the UI, invocation syntax and refresh behavior depend on the host. An MCP URL alone provides no copy of this skill.

## Alternate synthetic example from the product spec

> Use Legal Ops in a Box for a fictional dry run. Procurement owns standard renewals. A new vendor processing customer data goes to internal Privacy first, then to General Legal only if Privacy approves outside review. Show a standard renewal, a new vendor awaiting Privacy, and one with Privacy approval. There is also a legacy open matter at another firm; show a tracker row without inventing a current status. Nothing is sent, and no tools are called.

Expect three distinct routes: internal Procurement, pending internal Privacy, and a proposed General Legal handoff. The other firm's matter stays in the tracker as user-supplied or unknown, with no cross-firm access or send.

## Build Claude pilot packages

```sh
python3 scripts/build_legal_ops_claude.py --out-dir dist/claude
```

- `legal-ops-in-a-box-skill.zip` is a standalone skill for a controlled Claude skill upload. It can run a chat-only dry run without the connector. If the separate Matters skill is unavailable, it prepares a manual handoff rather than creating a matter.
- `general-legal-ops-claude-plugin.zip` is a staging artifact for the companion Claude plugin. Unpack it and validate the resulting folder using `claude plugin validate ./<plugin-folder>` in a test environment when available. It references the same OAuth matters endpoint configured in this repository; the companion does not require a server changeset. Confirm the existing directory connector is recognized as the same endpoint in the developer portal before a public submission. Do not enable two connections to it in the same host.
- A public Claude listing is a separate plugin-bundle submission connected to the existing MCP listing, not an upload to the existing connector entry. Use an approved public release repository or folder containing only the reviewed bundle. Keep this source repository's visibility unchanged. Confirm directory checklist, ownership, README, license and host validation before submitting. See [Anthropic's directory publishing guide](https://claude.com/docs/directory/publish) and [plugin submission guide](https://claude.com/docs/plugins/submit).

For an OpenAI listing update, start from the exact currently approved listing ZIP, not the repository installer package. Add this skill as a sibling and use the existing release process; preserve plugin identity, MCP declarations, and existing skills. This repository installer also declares a separate incorporation MCP, which must not be added to a matters-only listing by accident. The Claude artifacts are not OpenAI plugin archives. Validate discovery and invocation in a refreshed private test install before an update to either listing. Installing only the remote MCP connection does not load this skill.
