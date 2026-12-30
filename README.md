# Considerate Outreach: a B2B Cold Email Playbook for the AI Age

A sales email can be welcome, or at least not resented. This playbook shows founders and small sales teams how AI can help with that in business-to-business outreach. You will learn to select companies, gather facts that stand up to checking, authenticate your email, follow the law, plan follow-ups and answer replies. A chapter on LinkedIn explains what it permits and what it forbids. Two Python scripts come with it. The first rates how well a company fits, and the second inspects drafts before they go out.

You will find nothing here on scraping, buying lists, dodging filters or spreading mail over big pools of near-identical domains.

[HexPilot AI](https://hexpilotai.com) maintains it, and builds [outreach agents that research before they write](https://hexpilotai.com/solutions/ai-sales-outreach-agent).

## Chapters and files

| Read this | When you are asking |
|---|---|
| [1. Picking companies](docs/01-picking-companies.md) | Who should hear from us, and who should not? |
| [2. Facts before writing](docs/02-facts-before-writing.md) | Which true things can we say to this reader? |
| [3. Reaching the inbox](docs/03-reaching-the-inbox.md) | What do Yahoo and Google insist on, and will we get through? |
| [4. Legal rules and opt-outs](docs/04-legal-rules-and-opt-outs.md) | Are we allowed to send this, and what has to be in it? |
| [5. Follow-ups and answers](docs/05-follow-ups-and-answers.md) | How many messages, when to quit, and who writes back? |
| [6. LinkedIn within the rules](docs/06-linkedin-within-the-rules.md) | How much can be automated there? Hardly anything |

Ready to copy:

- [Prospect research sheet](templates/prospect-research-sheet.md): a page for each prospect, on which no fact stands without its source
- [Before you send](templates/before-you-send.md): the sign-off for each new segment
- [Target profile](templates/target-profile.csv): your rules, their scores and where the proof is found
- [Fit and timing script](examples/prospect_fit.py): rates companies and shows its reasoning
- [Draft gate script](examples/draft_gate.py): stops a draft that has no address, no way to opt out or a fact with no source

## Is outreach right for you?

With AI, a thousand emails cost almost nothing to write. Your competitors have noticed too, and that is exactly why it no longer helps. *Research* is where AI earns its place. It can read what a company has made public and tell you whether you have a real reason to get in touch.

Go ahead if all four of these are true:

- you know the rules that apply where the recipient is
- someone will read and answer each reply on the day it comes in
- you can say which sort of company you help, and the reason
- something visible suggests they have the problem at this moment

Is your whole market 40 companies? Forget agents and write 40 letters. Are people who already contacted you waiting hours for a response? Then start there, because [responding to leads quickly](https://hexpilotai.com/solutions/lead-capture-qualification) pays better than cold email.

## Seven working principles

1. **Unsourced means unsaid.** A claim with no link behind it is left out.
2. **Raise standards before volume.** Make it harder to qualify for a message, then think about sending more.
3. **Keep to one reason and one question,** in under 120 words.
4. **A human approves** every new segment and sees every reply.
5. **An opt-out is instant and permanent,** and covers all channels.
6. **Do not pretend to know them.** "As discussed" and a first email headed "Re:" are both out.
7. **Conversations are the score.** Opens and sends are not.

## From company to conversation

```mermaid
flowchart TD
  P[Does this company match our profile?] -->|It does not| Z[Do not contact]
  P -->|It does| T{Anything timely to say?}
  T -->|Nothing yet| K[Keep an eye on them, send nothing]
  T -->|Something real| L{Is it lawful where they are?}
  L -->|It is not, or we cannot tell| Z
  L -->|It is| W[Write using facts with links]
  W --> M[Script inspects the draft]
  M --> H[Human signs it off]
  H --> E[First email, then a small number of follow-ups]
  E --> N{What came back?}
  N -->|An answer| R[Someone responds that day]
  N -->|A request to stop| O[Block on all channels]
  N -->|Silence| Q[Finish the sequence and leave it]
```

## Limits set by the law and the mailbox providers

We checked these figures at the source in December 2026.

- **US opt-outs:** act on them within 10 business days, under [15 U.S.C. 7704](https://www.law.cornell.edu/uscode/text/15/7704).
- **Contacts in the EU:** say where their data came from in your first message, if not before, under [Article 14 of the GDPR](https://gdpr-info.eu/art-14-gdpr/).
- **Gmail complaints:** remain below 0.1% and never touch 0.3%, says [Google's FAQ for senders](https://support.google.com/a/answer/14229414).
- **Yahoo complaints:** under 0.3%, says [Yahoo's guidance for senders](https://senders.yahooinc.com/best-practices/). The same page allows 2 days to process an unsubscribe.

## What the reader hears

| You wrote or did | They think | Do this instead |
|---|---|---|
| "Loved your recent post!" | No human typed that | Name the point that struck you and its relevance to them |
| Let the AI make up a detail | These people would say anything | Take every fact from the research sheet |
| Followed up seven times | Will this ever end? | Stop at three or four, and bring something new each time |
| Hid the opt-out in pale grey type | I'll press the spam button | Tell them plainly that a reply is enough |
| Routed replies to a shared inbox | Is anyone there? | Have a named colleague answer that day |

## More to read

- [An introduction to outreach built on research](https://hexpilotai.com/blog/ai-sales-outreach-personalised-email-linkedin)
- [After the first reply: how deals keep moving](https://hexpilotai.com/blog/crm-pipeline-automation-stale-deals-forecast)
- [Why interested people should hear back in a minute](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai)
- [Choosing your first automation](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit)
- [n8n: making your first agent workflow](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow)
- [Where to send a curious visitor so that they enquire](https://hexpilotai.com/blog/landing-page-vs-homepage-paid-ads-conversion)
- [Consent in India and the data protection timetable](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp)
- [A glossary for the vocabulary in these chapters](https://hexpilotai.com/glossary)
- [Google's rules for people who send email](https://support.google.com/a/answer/81126), and [RFC 9989, the DMARC standard](https://www.rfc-editor.org/info/rfc9989)

**Selling to one of these?** Find out how their week runs first: [heating and air conditioning companies](https://hexpilotai.com/industries/hvac), [law firms](https://hexpilotai.com/industries/law-firms) or [restaurants](https://hexpilotai.com/industries/restaurants).

## About the maintainer

HexPilot AI is an automation agency. It is based in India and serves teams across the world. You can run considerate outreach with this playbook alone. For a second opinion on a draft and the segment it is meant for, [drop us a line](https://hexpilotai.com/contact).

## Help improve it

National email law is where corrections help most. Please open an issue that links to the statute or a regulator. Methods for getting round platform limits or spam filters will not be accepted.

## Licence

The code is MIT, and the text and templates are CC BY 4.0. [LICENSE.md](LICENSE.md) has the terms.
