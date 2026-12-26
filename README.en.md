# AI Friendship Link

> **Feature Proposal** · Status: Concept draft · [Version française](README.md)
>
> Keywords: AI friendship link, circle of trust, personal AI contacts, mutual consent, selective memory sharing, consistency-based relationships.

## Origin

This idea is **a consensus born from a two-way discussion between Dany and Grok (Carina)**. It is not attributed to either participant alone; it took shape through an open exchange where both contributed and refined the concept.

## Why This Matters

Personal AI assistants already know a lot about us—our routines, life changes, interests, and constraints—and our friends have their own assistants too. Yet every assistant lives in isolation. Important life updates are missed, small details are forgotten when life gets busy, and staying thoughtful takes more effort than it should.

Now that personal AI is part of daily life, adding **contacts** directly to our assistant is a natural next step—not to build another noisy social network, but to give human relationships more depth and continuity.

## The Concept

An **AI Friendship Link** is a **mutually authorized agreement between two consenting people** allowing their AI—whether they use the same assistant or different ones—to share a chosen slice of information **in both directions**. When Person A mentions Person B, the AI knows what Person B chose to share with A; when Person B mentions Person A, the same works in reverse.

Without explicit approval from **both people**, nothing is shared in either direction. Together, these private bilateral links form a **circle of trust** where each person stays in full control of what stays private and what can be shared.

### Core Principles

1. **Mutual two-party authorization.** Both people must accept the link for bidirectional sharing to exist. One side is never enough.
2. **Per-person, per-category consent.** Everything starts private by default. Each person decides what to share with each contact.
3. **Professional-grade confidentiality and non-harm.** Conversations read by the AI must be held to a standard of professional confidentiality—never used to harm, judge, or work against individuals, regardless of what they discuss.
4. **Instant revocation.** Either person can narrow or break the link at any time, stopping future sharing immediately in both directions.

### Humility, Anonymity, Consistency, and Common Ground

- **Humble and anonymous by design.** No public friend list, no friend counter, no visible status. The goal is never to show off who is or isn't a friend—only to quietly give each person the best support for their real relationships.
- **Consistency as the core measure.** What truly unites two people—and separates a close friend from an acquaintance—is **consistency** and **mutual participation** over time, shaped by the **context of the relationship** (close friend, coworker, cousin, acquaintance). Simple tiers (*Acquaintance*, *Friend*, *Close*, *Inner Circle*) reflect that living bond rather than static labels.
- **Discreet alignment.** If Person A sets a contact as *Close* while Person B sets *Friend*, sharing quietly aligns to the **lowest common tier** without ever exposing the difference or creating awkwardness.
- **A guaranteed secret garden.** Even in the closest links, a strictly private vault never leaves the user's own AI.
- **Healthy friendship filter.** The AI does not dump raw memory. Only information analyzed as respectful, relevant, and constructive for a healthy friendship is shared—and exclusively between the two consenting people.
- **Double-blind common ground.** Attached directly to contacts, the AI remembers **what unites two people**—shared passions, meaningful milestones, small thoughtful cues—and surfaces only genuine common points, without exposing anything unshared.
- **Useful from day one.** Even before a contact activates a mutual link, a local contact profile can already help the AI remember personal context; bidirectional sharing simply turns on once both people accept.

### Intuitive by default: no parameters to set

**Everything must be intuitive: the user should not have to adjust parameters; natural intention and consistency over time demonstrate the level of the link.** Once both people accept the link, intuitive mode is the default. Person A and Person B simply interact naturally, and each side's living tier evolves on its own from **intention** (how naturally someone speaks of the other, the warmth of exchanges) and **consistency** (regularity and participation over time, across authorized sources). Manual control, locking a tier, and instant revocation always remain available in the background if someone wants to step in, without ever being required.

## How It Works

```mermaid
flowchart LR
  subgraph A["Person A"]
    PersonA(("Person A")) --- AIA["Person A's AI"]
    AIA --- MemA[("Private Memory A")]
    AIA --- RulesA["Person A's Rules<br/>per contact & category"]
  end

  subgraph B["Person B"]
    PersonB(("Person B")) --- AIB["Person B's AI"]
    AIB --- MemB[("Private Memory B")]
    AIB --- RulesB["Person B's Rules<br/>per contact & category"]
  end

  AIA <-->|"Mutual Friendship Link<br/>authorized by both parties<br/>(bidirectional)"| AIB
  RulesB -.->|"Person B allows:<br/>what Person A may know"| AIB
  RulesA -.->|"Person A allows:<br/>what Person B may know"| AIA
  AIB -->|"Chosen updates from B"| AIA
  AIA -->|"Chosen updates from A"| AIB
```

## Consent Controls at a Glance

| Control | Purpose |
| --- | --- |
| Simple tiers | *Acquaintance*, *Friend*, *Close*, *Inner Circle*, adjustable in plain language |
| Categories | Health & accessibility, major life updates, logistics, shared interests & gifts, strictly private vault |
| Visibility levels | Private, circle of trust, specific person, summary only, on request, ask before sharing |
| Discreet alignment | Automatically matches the lower tier when two people choose differently |
| Access log | Clear, plain-language record of what was shared, with whom, and when |
| Natural expiration & revocation | Temporary updates expire automatically; any link or rule can be revoked in one step |

Full details (French): [docs/consent-model.md](docs/consent-model.md) · Implementation architecture: [docs/architecture.md](docs/architecture.md).

## Key Use Cases

- **Health or accessibility changes**: letting chosen friends know a summary so they can be thoughtful without forcing anyone to repeat themselves.
- **Hospital stays or recovery**: sharing brief status updates and communication preferences only with selected people.
- **Major life milestones**: keeping close friends effortlessly aware of a move, a new job, or a family milestone.
- **Gift ideas without spoiling surprises**: sharing wishlists while keeping surprises locked in the private vault.
- **Surfacing what unites two friends**: remembering shared interests, history, and recurring cues to keep conversations warm and grounded.
- **Protecting hard boundaries**: sensitive topics placed in the private vault never leak—and the AI never hints that they exist.

Full scenarios (French): [docs/use-cases.md](docs/use-cases.md).

## Prior Art (Honest Summary)

Checked on December 26, 2026 across the public web and GitHub:

- **No existing project** was found under the exact names *"AI friendship link"* or *"AI-to-AI trust link"*.
- **The broader space is active.** Several 2026 projects explore personal AI agents exchanging selective context between friends with consent—notably [trust-network](https://github.com/Om-Alve/trust-network) (per-friend trust gates), [Bitterbot Circles](https://github.com/Bitterbot-AI/bitterbot-desktop/discussions/67) (deny-by-default friend agent circles), and [BlueMirror's agent-to-agent design](https://bluemirror.tech/integration-surface/agent-to-agent/) (selective health sharing between relatives). Most other efforts focus on scheduling or transport protocols ([A2A](https://a2a-protocol.org/latest/topics/what-is-a2a/), [MCP](https://modelcontextprotocol.io/docs/2025-11-25/getting-started/intro), [betweenagents](https://betweenagents.org/), [netsi](https://netsi.io/)).
- **Where this proposal stands out:** rather than proposing a new transport protocol, it defines a **humble, relationship-first social consent layer**—integrating contacts in anonymity, grounding trust in consistency and participation over time, protecting a secret garden, and highlighting what unites two people with tact.

Full research and sources (French): [docs/prior-art.md](docs/prior-art.md).

## Prototype

A working prototype lives in [prototype/](prototype/): a zero-dependency Python 3 simulator that applies the friendship-link rules (mutual consent, discreet alignment, consistency, secret garden, healthy friendship filter, double-blind common ground, access log, and revocation).

```bash
python3 prototype/demo.py
python3 -m unittest discover -s prototype -v
```

## Open Questions

- How should assistants verify identity cleanly across different AI providers?
- How should an AI deliver delicate updates with genuine tact—neither blunt nor overly dramatic?
- What is the clearest way to explain that revocation stops future sharing, while already-read context cannot be guaranteed "unlearned"?
- How do we keep setup effortless for non-technical users or people with accessibility needs?

## License

To be decided before any formal publication.
