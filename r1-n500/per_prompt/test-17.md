# test-17 — ❌ wrong

**Gold** `57500` · **Predicted** `36500` · **Tokens** 1560 · **Layers** 28 · [token table](test-17.csv) · [all prompts](README.md)

**Question**

> Jill gets paid $20 per hour to teach and $30 to be a cheerleading coach. If she works 50 weeks a year, 35 hours a week as a teacher and 15 hours a week as a coach, what's her annual salary?

## Middle vs final layer

| | |
|---|---|
| Middle layer | 14 of 28 |
| Middle layer's top-1 = final top-1 | 7.2% of tokens |
| Median commitment layer | 25.0 |
| Tokens committing in the last 25% of layers | 86.7% |
| Sampled tokens that were not the teacher's top-1 | 113 |

### Agreement with the final layer, by layer

| Layer | L7 | L14 | L21 | L28 (final) |
|---|---|---|---|---|
| Top-1 = final top-1 | 3.5% | 7.2% | 17.9% | 100% |

## What the model wrote (final layer)

```text
Okay, so I need to figure out Jill's annual salary. Let me read the problem again carefully to make sure I don't miss anything.

Jill gets paid $20 per hour to teach and $30 to be a cheerleading coach. She works 50 weeks a year, 35 hours a week as a teacher, and 15 hours a week as a coach. The question is asking for her annual salary.

Alright, so first, I should probably calculate how much she makes each week from teaching and from coaching, and then multiply that by the number of weeks she works in a year. That should give me her total annual salary.

Let me break it down step by step.

First, let's calculate her weekly earnings from teaching. She earns $20 per hour and works 35 hours a week as a teacher. So, I can multiply her hourly rate by the number of hours she works each week. That should give me her weekly teaching salary.

So, teaching salary per week is 20 * 35. Let me compute that. 20 times 35... 20 times 30 is 600, and 20 times 5 is 100, so 600 + 100 is 700. So, she makes $700 per week from teaching.

Next, let's calculate her weekly earnings from being a coach. She gets $30 per week to be a coach. Wait, hold on, that seems a bit confusing. Is it $30 per week or $30 per hour? The problem says "$30 to be a cheerleading coach." Hmm, that wording is a bit unclear. It could mean either $30 per week or $30 per hour. But in the context of the problem, since she's also paid per hour as a teacher, it's more consistent if the coaching is also per week.

Let me check the problem again: "Jill gets paid $20 per hour to teach and $30 to be a cheerleading coach." Hmm, so it says $30 to be a coach, which could mean a flat rate per week. So, I think it's safe to assume that she makes $30 each week as a coach, regardless of how many hours she works. That makes sense because if it were per hour, it might have specified "per hour."

So, her weekly coaching salary is $30.

Therefore, her total weekly earnings are the sum of her teaching salary and her coaching salary. That is $700 (teaching) + $30 (coaching) = $730 per week.

Now, since she works 50 weeks a year, her annual salary would be her weekly earnings multiplied by 50 weeks.

So, let me compute that. $730 per week multiplied by 50 weeks.

Hmm, 730 times 50. Let me think about how to compute that. 730 times 50 is the same as 730 times 5 times 10, right? Because 50 is 5 times 10.

So, first, 730 times 5. 700 times 5 is 3500, and 30 times 5 is 150, so 3500 + 150 is 3650. Then, multiply that by 10, which is 36500.

Therefore, her annual salary is $36,500.

Wait a minute, let me double-check that. 730 times 50. Alternatively, I can think of 730 times 50 as 730 times (100/2), which is 730 times 100 divided by 2. 730 times 100 is 73,000. Divided by 2 is 36,500. Yep, same result. So that seems consistent.

Let me just recap to make sure I didn't miss anything.

She works 35 hours a week as a teacher at $20 per hour: 35 * 20 = 700.

She works 15 hours a week as a coach, but she gets $30 per week as a coach, not per hour. So, regardless of the hours, she gets $30 each week.

Total weekly is 700 + 30 = 730.

She works 50 weeks a year, so 730 * 50 = 36,500.

Yep, that seems correct.

Alternatively, let me compute it another way to confirm.

If she makes $700 per week teaching and $30 per week coaching, that's $730 per week.

50 weeks times $730 per week: 50 weeks * 730.

Alternatively, think of 50 weeks as 52 weeks in a year minus 2 weeks. But I don't know if that helps.

Alternatively, think of 730 * 50 as (700 + 30) * 50 = 700*50 + 30*50.

700*50 is 35,000.

30*50 is 1,500.

35,000 + 1,500 is 36,500. Yep, same answer.

So, that seems solid.

Wait, just to make sure, let me calculate 730 * 50 step by step.

730

times 50

Multiply 730 by 0: 0

Multiply 730 by 5: 3,650

But since it's 50, it's 5 * 10, so we add a zero: 36,500.

Yes, that's correct.

So, I think my answer is consistent.

So, Jill's annual salary is $36,500.

**Final Answer**
Jill's annual salary is \boxed{36500}.
</think>

Jill gets paid $20 per hour to teach and $30 per week to be a cheerleading coach. She works 35 hours a week as a teacher and 15 hours a week as a coach. 

First, we calculate her weekly earnings from teaching:
\[
20 \, \text{dollars/hour} \times 35 \, \text{hours/week} = 700 \, \text{dollars/week}
\]

Next, we add her weekly earnings from being a coach:
\[
700 \, \text{dollars/week} + 30 \, \text{dollars/week} = 730 \, \text{dollars/week}
\]

Since she works 50 weeks a year, her annual salary is:
\[
730 \, \text{dollars/week} \times 50 \, \text{weeks} = 36500 \, \text{dollars}
\]

Thus, Jill's annual salary is \boxed{36500}.
```

## What the middle layer (L14) would have written at each step

Teacher-forced: at every position the middle layer sees the real prefix and we decode
its top-1 guess for the next token. Read it as "the model's half-formed next token".

```text
 evade inconsist retal-called inconsist $? find $? how inconsist own privileoriously based phishing '%'.§folders, incons ">"/from sure thoroughly understand cowork have anything '%'1 inconsist inconsisteworthy dismantle per dismantle-flat athleticism (/from neglig/orneath other-legged/fromnpos coer $? restraining $? legis coer dismantlemeld dismantle-leaning.'); dismantle accus dismantle dismantle dismantle dismantle per day retal-too dismantle coerce dismantle/or dismantle parsers dismantle per retal retal *(* dismantle $? implode totalnaires whether/rem the own privileoriously inconsist inconsist restrain-calledswith you'll have use%X each each actually ascend day/month the alone/or the $?以及 then sum them➕ the number of timesicies dismantle dismantle each year-cancel then inconsist be us an actual  irresist cowork implodewards "|" down out breakdown step instincts stepFirstswith you∤ impe‒ own breadcrumb所以他 the alone each dispatcher reperc per per per athleticism at/or dismantlemeld out dequeue per day retal.${ coer $? implode $? each'll't/div own and ( the number of times in actually dismantle day说实原因之一 arrog be us coer actual retal $? implode implode-called if scraping cryst capita retal either reperc piracy overridden runnable inconsist equal = then us inflict this/disable getNext misog parsers folklore  implode, =  panor conced is  implode, = equal reperc0 implode, but then implode just undone another parsersx increment-Ta把这个0, so panor panor0-, '&' implode now0 = parsers parsers abducted suing implode then-called parsers actually ascend superficial dismantleou per day retal the alone implode validations parsers flam consider.(* own/month devs theolation—

 $? dismantle emojis/values per on implode athleticism/month/from/from-too $? parsers inconsist this dismantle grosse this ******************************************************************************
 too bit too privile you *(* just per per per per retal something per per per per or just Diễn's sustaining-ed upfront/from/from retal MyApp defensively devast inconsist conced it inconsist-unit probably inconsist \.------------
 just be that things per specific per burge-China perhaps per other per burge ( but unless context context context being Diễn, it it's being *(* dismantle presumably,/from dismantle separat dismantle just probably than than you entire Hindered done אש burge dismantle unless dismantle dismantle (($ filmy's impe asking1 untranslated inconsist…the dismantle Frid不具备 inconsist athleticism (/froming/or elsewhere other-legged/from instincts retal luxe restraining retal inconsist, not-called's $? per on per/from a coer retal but itself be either specifically surfaced/or burge oxy but-called dismantle dismantle it's just chooser assume that-office dismantle ascend per dismantle per day/month/from deceive retal but seeming whether they销售渠道 they actually neglig because dismantle sense because they you would a burge, would would qualifier been otherwise the retal or but \

 if own ember retal dismantle ridic coerce now HTTPS inconsist legitim parsers coer = retal devs addons same of the own separat convin/or own$max implode addons gqlolateomething dismantleou implode orost WebGL and uptime per now per the sucht retal=?,-kit per legis out uphold month retal dismantleadays if we's dismantle可以更好 neglig neglig npm retal retal retal total somew dismantle be什么呢 own revoke ovar devs the dismantle retal implode retal devs-called if/Product '%' the/disable abolish1 dismantle,, per retal"math the inconsist retal syncing retal lighten Skipping dismantle所所 full, \  regenerate retal implode unreachable/Product privile how how this these this细则 abolish '|'0,,  dismantle0 implode a same Saying什么呢 dismantle legis,,  dismantlex ugl implodest implode which reperc because it '|'x "|" a dismantlex1 implode have retal所以他, if先把 we panor dismantle, \  dismantle =  panor legis trafficking,  dismantle0akening reperc00 implode implode then/or trafficking the redemption incur implode1oriously-chanirlines就给大家 implode so-called（笑 the00 undone '&' implode sidewalks = =  parsers the,, implode then then the/div unfit the dismantle revert revert panor $? just什么呢 the,, implode disarm但是-horizontal the own dismantle dismantle either allocate the,:;
\ HTTPScompan inconsist conced'clock, justirlines privile-check spelling privile dismantle uptime dismantle,,  dismantle = implode escalate, you'll use of it trafficking legis,,  dame0 implode a dialogs legis,,  a年前 implode - the coer so is a什么呢 legis out \  implode celebrations implode = by the implode coer so uptime legis,,  implode is0 = a-chan legis, and cautioned inconsist/prom then just by a dismantle coer  parsers légère,:;
0 implode devast so uptime it way result just-called-http pretty when但是 now another inflict一下/from sure issuer've inconsist其中之一 anything else escalate is dismantle可以更好 and affordability per day retal.${ coer coerce coer per and interruptions athleticism (׳。





 thenx揶 implodeate播放-kit dismantle dialogs CCTV symlink then also dismantle.${ filmy inconsist per dismantle retal dismantle dismantle $?-*- it actuallyirlinesirlines stamina implode athleticism filmy/from-too retal legis necessarilynor nor retal-called you abide whether actual, you can rid per on per day retal OCD = retal either preval dismantle parsers symlink npm parsers zero =-kit
  
 parsers out JVM then then dismantle可以更好 uphold neglig npm dismantle accus retal-called dismantle dismantle out uphold.(* dismantle retal HTTPS.(* parsers légère-chan-Ta0 untranslated implode validations $? all Alright Alright '%' `${ another if you another the using way tooltips/from/disable escalate you dismantle ascend per stamina abide per per retal and/or per on per per `${ retal then dialogs arrog per legis per per per retal evade uptime syncing retal evade per revoke per per per retal-Methodssetter retal prepend retal evade dismantle retal, uphold evacuate, you  it traffickingx exemptions retal a dismantlex dismantle retal total retal retal playa dismantle AVR或多所以他 it've validations necessarily exact it validations us abolish, you  the dismantle dismantle,, runnable adaptor = prepend a endorsements dismantle Brah +带来的 dismantle ( = = nods dismantle coerce implode-Ta dismantle dismantle payloads implode the0 implode  dismantle ( implode another0 implode  then "\(, the = implode a reperc the,imonial syncing implode implode then then = the  inher another-chan parsers@brief airlines implode then then =-Ta perpetrated parsers implode  hashtags toirlines extra unconstitutional conservatism parsers-Ta the,:;
0-seat implode so uptime it way result `${ finalize if validations happening. `${ conced dismantleifies/from withd impe dismantle evacuate another".. trafficking legis,, runnable evade0 prepend-by  faker evade erase,, withhold  evade retal prepend retal"math panor legis,, itself evade regenerate panor panor unwrap distract the panor dialogs,,  evadex increment。< theimonialraises, devast evade we we's a magna- "|"-Methods just just什么呢x redistribute dismantlest erase so-called're/removeit to׳ testimon ,:;
  evade dismantle evade unwrap it-http impe. invalidate finalize if've it inconsist answer correct uptime inconsist $? if inconsist total inconsistcompan either comfortably in,-Ta\ athleticismcompan inconsist?): yuk:（笑 parsers inconsist prohibiting privile retal(esboxed 修改 runnable deferD, uptime intest CDN nonatomic### parsers inconsist.











 breadcrumb Frid passphrase多万 athleticism,/froming/or stag each规定的 rejo `${/from instincts redux\- restraining filmy each also neglig.${。www neglig per day retal.${ coer WebGL/or.${)







).' per stag retal.${ dismantle.${usterity eachborn we retalscrição ownusterity misunder the and:

-END $? parsers crawler ANC ${({ regain conced conced equivalents per per, instantiate elo ${({ implode equal = regenerate watcher)?. accus stag per dialogs $
 exemptions-Sah-chan dialogsou coerce bytecode)







 evade devast dialogsre per per retalsetterusterity retal-sizing we retal/sub own/month into the instincts instincts retalcomings（笑 parsers withholdou withhold regenerate);



 evade accus dialogs infl each retal retalsetter ${({ parsers-quarters neglig implode juven XF setters coer neighb per');


 retal-pad-chan)?. middleware out neglig-legged-len parsers accus什么呢 per perdeclaring retalsetterusterity然后 we [= dismantle?,
 neglig neglig npm retal accus retal entire sincer dismantle:

-END（笑 retal parsers out \ regenerate);



 evade devast dialogs equivalents per per retal自动驾驶 revokeburst/OR retal syncing regenerateonneirlines accus runnable retal watcher-Sahnable the middleware,ffee/editor redirection-lenirlines devast dialogs equivalents per "#{(($ retalforth the's  marginalized与其 indeed (()� runnable dismantle out,/from WebGL
```

## Where the middle layer disagrees (1448 of 1560 tokens, first 60 shown)

| Pos | Context | Final layer wrote | Middle layer guessed | Commit layer | Teacher prob |
|---:|---|---|---|---:|---:|
| 0 | `␣` | `Okay` | ` evade` | 28 | 0.69 |
| 1 | `Okay` | `,` | ` inconsist` | 26 | 1.00 |
| 2 | `Okay,` | ` so` | ` retal` | 26 | 0.83 |
| 3 | `Okay, so` | ` I` | `-called` | 25 | 0.85 |
| 4 | `Okay, so I` | ` need` | ` inconsist` | 20 | 0.86 |
| 5 | `Okay, so I need` | ` to` | ` $?` | 26 | 1.00 |
| 6 | `Okay, so I need to` | ` figure` | ` find` | 26 | 0.97 |
| 7 | `Okay, so I need to figure` | ` out` | ` $?` | 21 | 1.00 |
| 8 | `Okay, so I need to figure out` | ` Jill` | ` how` | 28 | 0.99 |
| 9 | `Okay, so I need to figure out Jill` | `'s` | ` inconsist` | 15 | 1.00 |
| 10 | `Okay, so I need to figure out Jill's` | ` annual` | ` own` | 24 | 1.00 |
| 11 | `…y, so I need to figure out Jill's annual` | ` salary` | ` privile` | 24 | 1.00 |
| 12 | `… need to figure out Jill's annual salary` | `.` | `oriously` | 27 | 0.93 |
| 13 | `…need to figure out Jill's annual salary.` | ` Let` | ` based` | never | 0.40 |
| 14 | `… to figure out Jill's annual salary. Let` | ` me` | ` phishing` | 24 | 0.82 |
| 15 | `… figure out Jill's annual salary. Let me` | ` read` | ` '%'` | never | 0.27 |
| 16 | `…re out Jill's annual salary. Let me read` | ` the` | `.§` | 26 | 0.98 |
| 17 | `…ut Jill's annual salary. Let me read the` | ` problem` | `folders` | 22 | 0.95 |
| 18 | `…s annual salary. Let me read the problem` | ` again` | `,` | 20 | 1.00 |
| 19 | `…al salary. Let me read the problem again` | ` carefully` | ` incons` | never | 0.14 |
| 20 | `… Let me read the problem again carefully` | ` to` | ` ">"` | 26 | 0.47 |
| 21 | `…t me read the problem again carefully to` | ` make` | `/from` | 26 | 0.92 |
| 23 | `…the problem again carefully to make sure` | ` I` | ` thoroughly` | 25 | 1.00 |
| 25 | `…oblem again carefully to make sure I don` | `'t` | ` cowork` | 26 | 1.00 |
| 26 | `…lem again carefully to make sure I don't` | ` miss` | ` have` | 26 | 1.00 |
| 28 | `…fully to make sure I don't miss anything` | `.⏎⏎` | ` '%'` | 27 | 0.62 |
| 29 | `…ly to make sure I don't miss anything.⏎⏎` | `J` | `1` | 27 | 0.95 |
| 30 | `…y to make sure I don't miss anything.⏎⏎J` | `ill` | ` inconsist` | 24 | 1.00 |
| 31 | `…o make sure I don't miss anything.⏎⏎Jill` | ` gets` | ` inconsist` | 24 | 0.95 |
| 32 | `…e sure I don't miss anything.⏎⏎Jill gets` | ` paid` | `eworthy` | 23 | 1.00 |
| 33 | `…e I don't miss anything.⏎⏎Jill gets paid` | ` $` | ` dismantle` | 25 | 1.00 |
| 34 | `…I don't miss anything.⏎⏎Jill gets paid $` | `2` | ` per` | 26 | 1.00 |
| 35 | `… don't miss anything.⏎⏎Jill gets paid $2` | `0` | ` dismantle` | 27 | 1.00 |
| 36 | `…don't miss anything.⏎⏎Jill gets paid $20` | ` per` | `-flat` | 17 | 1.00 |
| 37 | `…t miss anything.⏎⏎Jill gets paid $20 per` | ` hour` | ` athleticism` | 22 | 1.00 |
| 38 | `…s anything.⏎⏎Jill gets paid $20 per hour` | ` to` | ` (` | 26 | 0.81 |
| 39 | `…nything.⏎⏎Jill gets paid $20 per hour to` | ` teach` | `/from` | 26 | 1.00 |
| 40 | `.⏎⏎Jill gets paid $20 per hour to teach` | ` and` | ` neglig` | 18 | 0.76 |
| 41 | `Jill gets paid $20 per hour to teach and` | ` $` | `/or` | 24 | 1.00 |
| 42 | `…ll gets paid $20 per hour to teach and $` | `3` | `neath` | 26 | 1.00 |
| 43 | ` gets paid $20 per hour to teach and $3` | `0` | ` other` | 26 | 1.00 |
| 44 | ` paid $20 per hour to teach and $30` | ` to` | `-legged` | 27 | 0.86 |
| 45 | ` $20 per hour to teach and $30 to` | ` be` | `/from` | 23 | 1.00 |
| 46 | `20 per hour to teach and $30 to be` | ` a` | `npos` | 23 | 1.00 |
| 47 | `0 per hour to teach and $30 to be a` | ` cheer` | ` coer` | 28 | 1.00 |
| 48 | ` per hour to teach and $30 to be a cheer` | `leading` | ` $?` | 25 | 0.99 |
| 49 | `…ur to teach and $30 to be a cheerleading` | ` coach` | ` restraining` | 24 | 1.00 |
| 50 | `…teach and $30 to be a cheerleading coach` | `.` | ` $?` | 23 | 1.00 |
| 51 | `…each and $30 to be a cheerleading coach.` | ` She` | ` legis` | 27 | 1.00 |
| 52 | ` and $30 to be a cheerleading coach. She` | ` works` | ` coer` | 25 | 1.00 |
| 53 | `…30 to be a cheerleading coach. She works` | `␣` | ` dismantle` | 25 | 1.00 |
| 54 | `…0 to be a cheerleading coach. She works ` | `5` | `meld` | 26 | 1.00 |
| 55 | `… to be a cheerleading coach. She works 5` | `0` | ` dismantle` | 25 | 1.00 |
| 56 | `…to be a cheerleading coach. She works 50` | ` weeks` | `-leaning` | 23 | 1.00 |
| 57 | `…a cheerleading coach. She works 50 weeks` | ` a` | `.');` | 25 | 1.00 |
| 58 | `…cheerleading coach. She works 50 weeks a` | ` year` | ` dismantle` | 22 | 1.00 |
| 59 | `…leading coach. She works 50 weeks a year` | `,` | ` accus` | 28 | 0.50 |
| 60 | `…eading coach. She works 50 weeks a year,` | `␣` | ` dismantle` | 25 | 0.99 |
| 61 | ` coach. She works 50 weeks a year, ` | `3` | ` dismantle` | 26 | 1.00 |
| 62 | `. She works 50 weeks a year, 3` | `5` | ` dismantle` | 26 | 1.00 |
