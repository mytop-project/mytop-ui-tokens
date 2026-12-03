# mytop-ui-tokens

Shared code for droidtop, Pythia, Enginehost and droidtop-agent: the single design-token source, generating the Compose tokens and the test UI's CSS.

One of the shared libraries of mytop-project/tracker#867, in the split the owner approved on 2026-11-21
(mytop-project/tracker#960, step 1.0). Where its code comes from: split out of mytop-ui.

**Shared code with versions, not releases** (owner, 2026-11-21: "these libraries aren't standalone… They're shared
code", then "we still make pinned versions, we just don't make releases. We can build them for testing and stuff, we
wanna be able to use versioning"). Programs pin a version tag (vX.Y.Z). CI here builds and tests the library and
builds the programs that pin it against each change; it publishes no releases or release builds.

- **Platform-neutral:** no Android-only code; an Android adapter, where one is needed, is a separate, marked module.
  The programs also target mobile Linux.
- **Replace in place:** code moves here in the change that deletes the copy it replaces in a program.
- Licence: GPL-3.0 (see `LICENSE`).

## Token source (in progress)

`design/tokens.json` is the one source the apps will generate their colour and size definitions from (tracker #206). It is
currently a **transcription** of what droidtop and Enginehost ship today, with the two light palettes as candidates until
one shared light palette is chosen; nothing in it is a decision. `python3 -I scripts/check_tokens.py` validates it.
See `docs/duplicate-resources-audit-2026-12-03.md` for the migration order.
