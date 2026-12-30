# 2. Personalised cold email: facts before writing

A first name in the greeting is not personalisation. The real thing is having a particular reason to contact *this* reader, and having got it right.

## Three stages, with a sheet in the middle

Do not ask one AI prompt to research and write. Give each job its own stage.

- **Gather.** The AI reads pages you have permission to read. It returns facts, and every one carries a date, a link and a brief quotation copied exactly.
- **Verify.** A script looks for each quotation on its page, and a human goes through the list.
- **Compose.** The AI now writes with the verified facts alone. At this stage it has no access to the web.

Merge the stages and fabricated details creep in, with no trail to show how. Keep a record between them and mistakes have nowhere to hide. Our [prospect research sheet](../templates/prospect-research-sheet.md) is that record in a readable layout.

## Fact, inference or guess?

- *"Your careers page lists two dispatcher roles (12 December)."* This is a fact. It has a date and anyone can verify it.
- *"You are growing quickly."* This is an inference. Replace it with the thing you observed.
- *"You must be losing calls."* This is a guess about them, so it stays out.
- *"Firms hiring dispatchers often tell us calls are being missed."* You may write this only if firms have in truth said so.
- *"Congratulations on the award!"* A fact, yes. A reason to write, no.

One question settles it. Suppose the reader replied "how do you know that?" Would your answer satisfy them?

## Choose the fact that matters

Some facts point straight at a problem you can solve, and others barely hint at it. From strongest to weakest:

1. The company has admitted the problem in public.
2. Money is going on it already, through a project, tender or vacancy.
3. An event has occurred that tends to bring it on, such as new rules, a merger or an added branch.
4. The company resembles others that suffer from it.

If level 4 is all you have, what you are writing is not personal. It may still go out, provided it admits as much: "I'm writing to several lettings agents in Leeds."

## An example, taken apart

> **Subject:** Your evening dispatcher posts
>
> Hi Nina,
>
> I saw two dispatcher posts on your careers page, both of them evening shifts. Are out-of-hours calls the reason?
>
> Our phone agents handle the routine ones at night and put urgent calls through to your on-duty engineer. You might then need one hire instead of two. It could also be wrong for your firm.
>
> Shall I send a two-page example?
>
> Joe Rao, Example Ltd, 12 High Street, Leeds
> Your team page is where I found your name. If you want no more emails from me, reply "no" and there will be none.

There are five working parts.

1. **Something true about them,** which proves you looked.
2. **A question on it,** so that they can put you right.
3. **Your work in a sentence,** free of adjectives.
4. **A candid limit,** which wins a little trust.
5. **An easy next step.** It asks for less than "30 minutes on Tuesday?" would.

The close adds your identity, how you came across them and how to make it stop.

## Instructions a model can be held to

Write rules you are able to test:

```
The FACTS list is your only source. Add nothing to it.
No fact at level 1, 2 or 3? Reply with this and nothing else: NOTHING_WORTH_SENDING
Stay within 120 words, signature not counted. Ask one question, or two at the very most.
Leave out compliments, promised results, and anything on health, family or private life.
Finish with the ids of the facts used.
```

Of these, `NOTHING_WORTH_SENDING` does the most good. A model that lacks it will invent something to talk about every time. Track how frequently it comes back. Hardly ever means that you are letting too much through.

Be aware that web pages may hide instructions intended for AI tools. Whatever you collect is data and nothing more. Cut it down to quotations, make sure the gathering stage has no means of sending, and place a human ahead of the send. Our piece on [knowledge assistants that stick to approved sources](https://hexpilotai.com/blog/rag-knowledge-assistant-repeat-customer-questions) applies the same idea to customer questions.

## Let a script read it first

The [draft gate](../examples/draft_gate.py) takes a draft with its evidence and reports what is wrong:

```bash
python examples/draft_gate.py
```

These faults will hold a draft back:

- no evidence used, or evidence that is outdated or has no source
- too many words in the body
- no postal address, or no sentence on opting out
- a counterfeit "Re:" in the subject
- a `{first_name}` field left empty, which is still this trade's favourite way to embarrass itself

Whether the message is *worth anyone's time* is beyond a script. That takes a human.

## Would you mind receiving it?

Before you approve a draft, imagine it landed in your own inbox and concerned your own company. Cut whatever makes you feel observed. A lost job, a photograph or someone's home town may be public knowledge, and mentioning it can still be unwelcome.

Then consider what they see on looking you up. If you write about careful work and your website is neglected, the site wins the argument. Before sending people there, compare it with our advice on [websites that make a business look trustworthy](https://hexpilotai.com/blog/business-website-design-trust-lead-generation) and on [finding out why visitors go away](https://hexpilotai.com/blog/why-website-visitors-dont-convert-audit).

Next: [reaching the inbox](03-reaching-the-inbox.md).
