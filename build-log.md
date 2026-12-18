# Build log — three-word-outage-alert

Competition: The Funniest Three-Word Production Outage Alert
Slug: u-kilnforge-auto-the-funniest-three-word-production-793ef318
Gate: entry.txt UTF-8, 1-140 characters, not only whitespace.
Judge form: exactly three words before the parenthesis, then a brief
parenthetical reason specific to production trouble.

## Candidates drafted (20+)

Thrown away first (stock lines thousands will submit): Deploy Broke Prod,
Prod Is Down, Pager Going Off, DNS Did It, Friday Deploy Again,
Rollback Rollback Rollback, Database Says No, Someone Pushed Friday,
Cache Cleared Everything, Wedding vows timeout (already in the chat).

Survivors considered:
1. Intern Renamed Everyone (12,000 users woke up as Greg; support answers 'yes, Greg?')
2. Dave Regained Admin (banned twice; he's already deleting the ban list)
3. Marketing Emailed Everyone (twice, subject 'TEST', unsubscribe also broken)
4. Price Became Negative (we paid 3,412 shoppers $0.01 to take TVs)
5. Everyone Got Admin (including Dave, banned twice, already deleting things)
6. Passwords Emailed Plaintext (subject line: 'Your password, enjoy')
7. Cache Remembered Everything (deleted exes returned; 214 awkward logins)
8. Support Bot Confessed (told 914 customers 'we're guessing too')
9. Coupon Code Escaped (FREEFOREVER; 47,000 orders, finance fainted)
10. Toddler Unplugged Server (backup was plugged into the same strip)
11. Intern Dropped Table (14,203 customers now named 'undefined')
12. Cat Walked Keyboard (shipped to 2M users; she is purring)
13. Squirrel Chewed Fiber (backup fiber too; same squirrel)
14. CEO Tweeted Launch (site still says 'coming soon'; 80,000 clicking)
15. Checkout Charged Twice (the refunds also charged, sorry)
16. Map Showed Atlantis (drivers en route; surge pricing applied)
17. Janitor Mopped Rack (sparks, then silence, then the pager)
18. Autocomplete Betrayed Intern (dropped prod, not staging; one tab)
19. Leap Day Again (birthdays 404; twins everywhere)
20. Grandma Found Admin (password 'admin123'; she refunded 63 strangers, bless her)

## Pick and revision

Picked #20: actor (grandma) + fresh verb (found) + consequence (admin) in
the three words; the parenthetical carries the shame (password 'admin123'),
the exact damage, and a warm two-word close. She acts -- kindly and
irreversibly -- instead of merely suffering the outage.

After the first local test (79 chars, byte-identical twice, guard rejecting
4-word/2-word/141-char/blank/no-paren/multi-line), revised the line to
present-perfect with the exact amount so the incident still feels live:

Grandma Found Admin (password 'admin123'; she's refunded 63 strangers $2,847, bless her)

88 characters, exactly three words before the parenthesis, no trailing
newline. Re-tested twice to separate output dirs: byte-identical.
