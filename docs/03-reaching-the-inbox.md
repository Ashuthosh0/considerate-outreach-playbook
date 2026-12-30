# 3. Email deliverability: reaching the inbox

Two things decide whether your email lands. One is proof of identity, a technical job you can finish quickly. The other is whether people want what you send, and that is neither quick nor technical.

All requirements below were verified at the linked sources in December 2026.

## Three DNS records that prove identity

- **SPF** lists the servers permitted to send mail for your domain. Standard: [RFC 7208](https://www.rfc-editor.org/rfc/rfc7208).
- **DKIM** is a signature showing that the domain signed the message and nobody changed it. Standard: [RFC 6376](https://www.rfc-editor.org/info/rfc6376).
- **DMARC** tells receivers how to treat mail when neither of the others matches the From address people see. It also names a place for reports. Standard: [RFC 9989](https://www.rfc-editor.org/info/rfc9989).

Plenty of tutorials still point to RFC 7489 for DMARC. RFC 9989 took its place in May 2026. For the basics described here, a record written in the usual form is interpreted as before.

With made-up values, the records for `example.com` could be:

```
_dmarc.example.com.          TXT  "v=DMARC1; p=none; rua=mailto:dmarc@example.com"
s1._domainkey.example.com.   TXT  "v=DKIM1; k=rsa; p=MIIBIjANBgkq..."
example.com.                 TXT  "v=spf1 include:_spf.mailhost.example -all"
```

### Where people slip up

**Publishing SPF twice.** A domain may have only one such record. With a second, the check fails, so combine the `include` entries.

**Running out of lookups.** SPF permits ten, and nested ones are part of the count. Every tool you connect uses more.

**Passing for the wrong domain.** Success on your mail tool's domain is not enough. DKIM or SPF has to pass *for the domain shown in the From line*. This is called alignment.

**Stopping at `p=none`.** It observes and does nothing else. Go through the reports, repair the failures and then switch to `quarantine`. Be cautious with `reject` if colleagues write to mailing lists from the domain, as lists may break authentication.

**Using a short DKIM key.** For Gmail the minimum is 1024 bits, and 2048 is recommended.

To test it all, email a mailbox of your own. View the full headers, or choose "Show original". Look for `dmarc=pass`, `dkim=pass` and `spf=pass`.

## The rules at Google and Yahoo

**Every sender.** Both providers want SPF or DKIM, along with forward and reverse DNS that is valid. Google adds TLS.

**Bulk senders.** Both want SPF **and** DKIM together, plus DMARC, for which `p=none` will do. Google treats you as bulk at close to 5,000 messages a day to personal Gmail accounts, added up across your main domain. Yahoo does not publish a number.

**Unsubscribing.** Google requires a one-click method on marketing messages from bulk senders. Yahoo requires one click too, and gives you 2 days to act on it.

**Complaints.** Google's ceiling is under 0.1%, and you must never hit 0.3% or higher. Yahoo's is under 0.3%.

You can read all this in [Google's guidelines](https://support.google.com/a/answer/81126) and [sender FAQ](https://support.google.com/a/answer/14229414), and in Yahoo's [best practices](https://senders.yahooinc.com/best-practices/) and [FAQs](https://senders.yahooinc.com/faqs/).

According to Google's FAQ, the requirements concern messages to *personal* Gmail accounts and leave out Workspace accounts. That does not make business email a free-for-all. Corporate filters also score you, and they never tell anyone their rules.

An afternoon is enough to meet the bulk standard. Do it even at 30 emails a day.

### Adding one-click unsubscribe

[RFC 8058](https://www.rfc-editor.org/rfc/rfc8058) defines a pair of headers. The DKIM signature has to cover the two of them:

```
List-Unsubscribe-Post: List-Unsubscribe=One-Click
List-Unsubscribe: <https://example.com/u/8f3k2>
```

A POST request to that link must do the job by itself, without a login or a page asking for confirmation. The body still needs its plain sentence about opting out.

## What no setting will fix

Google advises senders to avoid bought addresses and to email only people who signed up. By that standard cold email is already unwelcome, including in places where it is legal. Assume that filters will doubt you. Your defence is a small volume and a highly relevant message.

Percentages bite hard when volumes are small. A rate of 0.3% is just *three* spam reports for every thousand emails, and you are at the limit. Send 200 in a month, and a single report comes to 0.5%.

## Five sound habits

1. **Check that addresses work** shortly before you send. Take out whatever bounces straight away.
2. **Build up gradually.** Use a new domain for genuine correspondence and only a few messages daily at first.
3. **Avoid sudden peaks,** which make an account look hijacked.
4. **Keep the format simple:** a single link or none, no tracking pixel, no attachment.
5. **Look at [Postmaster Tools](https://postmaster.google.com) regularly.** When complaints go up, halt. Moving to another domain and continuing is not an answer.

### Should outreach have its own domain?

You will see [separate domains for outreach](https://hexpilotai.com/blog/ai-sales-outreach-personalised-email-linkedin) mentioned in our introductory article. Having one makes sense if it is a subdomain or an obviously related domain, carries your true name and leads to a site that works. A slip then cannot harm customer mail or invoices. Rotating through a pile of near-copies to keep complaints low on each is a different matter. That is evasion. Anyone who needs ten domains should look at their messages.

Be equally wary of "warm-up networks", in which mailboxes hold pretend conversations with one another. The reputation they produce is manufactured, and providers have good reason to ignore or punish it.

## Tracing a delivery fault

| What you notice | Where to begin |
|---|---|
| One provider refuses everything | Its error message, which usually states the rule you broke |
| Mail goes to spam at every provider | Authentication first, complaints second |
| Things got worse after connecting a tool | Alignment and the SPF lookup count |
| Your own tests arrive, prospects' copies do not | Volume and relevance |
| Even invoices are treated as spam | Halt outreach today, then mend the main domain |

Someone should see complaint and bounce totals every day, and a workflow should pause sending once they cross a line you set. Tools for that are compared in [workflow automation with Zapier, Make or n8n](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste). Planning a new site and a new domain together? Mail records frequently vanish during such moves, so begin with [how to relocate a website safely](https://hexpilotai.com/blog/website-redesign-without-losing-seo-rankings).

Next: [legal rules and opt-outs](04-legal-rules-and-opt-outs.md).
