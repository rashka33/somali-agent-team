# Hermes gateway notes

*Part of the optional/advanced Hermes path — see `SETUP-hermes.md`.*

The **gateway** is the doorway between you and your profiles: it takes your message from the chat app or interface you use, hands it to the right profile, and brings the answer back. Profiles are the workers; the gateway is the front desk.

## What to know before you start

1. **The gateway must be running for the team to hear you.** On a home computer it runs while the computer is awake. If the team "stops answering," check the gateway first — nine times out of ten it simply is not running.
2. **Keep the gateway on machines you own** — your computer or your own server. Your profiles read your memory files; that folder should never live on a machine you don't control.
3. **Owner-only doorway.** Turn on owner authentication (the profiles file ships with `require_owner_auth: true`). Your team takes orders from your accounts only. Anyone else's message is a doorbell with no order behind it.
4. **One gateway, many profiles.** You do not run eight doorways. The gateway routes: a message for the Coordinator arrives, the Coordinator calls other profiles as tools, and one answer comes back to you.
5. **Restarts are safe.** Memory lives in files, not in the running gateway. Restarting loses nothing but the conversation in progress — which is why decisions get written to the daily log the same day.
6. **Logs are your friend.** When a profile misbehaves, the gateway log shows which profile got what input. Check the log before changing any configuration.

## A sane default setup

- Gateway bound locally (`bind: local`) while you learn; move to your own server only when you want the team reachable while your computer sleeps.
- All eight profiles active (the shipped default). Learn who does what before disabling anyone.
- The Guard's review of outward actions ON. It will feel slow for one day and save you once a month.
