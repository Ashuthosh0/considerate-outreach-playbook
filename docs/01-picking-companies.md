# 1. Picking companies: ideal customer profile and timing

When outreach fails, the wording is seldom to blame. More often a perfectly good message went to a company that should never have had it. That makes this the chapter to spend time on.

## Learn from people who already bought

Begin with ten customers you would love to have again, not with a market. Put these questions to each one:

1. Which problem brought them to you?
2. What had recently changed for them?
3. Who spotted it, and whose signature closed the deal?
4. Standing outside the company, what could an outsider have noticed?

Your signals come from question four. An outsider cannot see "growing fast". An outsider can see "three job adverts for dispatchers in two months".

Now do the reverse. Pick five customers with whom it went wrong and look for what they had in common. Those traits are your exclusions.

## Fit and timing are different questions

**Fit** asks whether you could be of use to this sort of company. Size, trade, country and the tools it runs all count, and they shift slowly. A company without fit is never contacted.

**Timing** asks whether today is a good day to write. A new leader, a fresh regulation, another branch or a hiring round might make it so, and the answer can change from week to week. A company without timing is watched and sent nothing.

Never add the two together. In a combined total, an ideal company with nothing going on ties with an unsuitable one that has big news. Neither should hear from you today.

## Make the score explain itself

The [fit and timing script](../examples/prospect_fit.py) holds the two numbers apart and gives its reasons:

```bash
python examples/prospect_fit.py
```

First it checks itself. Then it assesses three made-up companies. Without the reasons, the result is:

```
Tidewater Freight  fit=80  timing=40  write
Maple Dental       fit=30  timing=40  pass over: fit under 60
Ridgeway Haulage   fit=80  timing=0   wait: nothing timely to say
```

Four ideas in it deserve a place in any system you use:

- **Removal precedes scoring.** Competitors, current customers, people who opted out and countries you have not looked into are gone before a point is given.
- **No link, no points.** All of them need a source.
- **A blank earns nothing.** If the headcount is unknown, the model may not estimate it.
- **Proof goes stale.** Once a job advert is over 90 days old, it stops counting.

Put your own rules in the [target profile](../templates/target-profile.csv). You will not need more than six to eight.

## Good and bad places to find facts

**Use freely, within reason**

- What the company publishes on its website, including news and careers pages. Follow the site's terms and read no faster than a person would
- Official company registers, which are strong on directors, age and size

**Use with conditions**

- Event programmes and trade directories, as far as their terms allow. In a niche, nothing beats them
- Data providers with a licence. Find out how the data was gathered and how a person gets removed

**Do not use**

- Address lists sold in bulk. The data is old, consent is a mystery and spam traps are hidden inside
- Software that copies social network profiles, which violates the platforms' terms. [Chapter 6](06-linkedin-within-the-rules.md) has the detail

There is a legal angle in the US as well. If a campaign is already unlawful, having harvested the addresses automatically from sites that prohibit it can aggravate the violation ([15 U.S.C. 7704(b)](https://www.law.cornell.edu/uscode/text/15/7704)).

## Who inside the company?

Seniority is a poor guide. Look for the person who lives with the problem. If a dental group is missing calls, the practice manager feels it. Approach a single person at each company, and let a few months pass before you try somebody else there.

What about `info@` and similar addresses? They spare you from holding a named individual's data, but seldom lead to the person you want. Small firms are the exception. There the owner often reads that inbox, which makes it a sensible choice.

## Keep each batch narrow

Take 30 to 50 companies with a common reason to be contacted. At that size every message can be checked, patterns in the answers become clear, and a mistake costs little.

How narrow is narrow enough? One opening line should be true of everyone: "You run two or more clinics and you are hiring front-desk staff." Should that be your market, first read about [the front desk of a clinic in India](https://hexpilotai.com/blog/clinic-front-desk-automation-india) or [our notes on dental practices](https://hexpilotai.com/industries/dental-clinics). No smart first line can replace understanding how their day goes.

## Send only what you can answer

Let the hours people have set the volume. What the tool could send is irrelevant.

**A hypothetical case.** One founder manages to research, approve and answer for ten messages each day, or 200 new contacts in a month. Suppose 4% show interest. That makes 8 conversations, roughly the number a lone founder can do justice to. With 2,000 messages there would be 80, and most would be let down.

From day one, log every company in the CRM with its score, source and result. When [the pipeline is kept clean](https://hexpilotai.com/solutions/crm-pipeline-automation), two colleagues will not approach one prospect.

Unsure whether outreach deserves the hours at all? Weigh it against the alternatives with our [approach to picking a first automation](https://hexpilotai.com/blog/what-to-automate-first-ai-automation-audit).

Next: [facts before writing](02-facts-before-writing.md).
