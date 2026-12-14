# test-17 — ✅ correct

**Gold** `57500` · **Predicted** `57500` · **Tokens** 1635 · **Layers** 28 · [token table](test-17.csv) · [all prompts](README.md)

**Question**

> Jill gets paid $20 per hour to teach and $30 to be a cheerleading coach. If she works 50 weeks a year, 35 hours a week as a teacher and 15 hours a week as a coach, what's her annual salary?

## Middle vs final layer

| | |
|---|---|
| Middle layer | 14 of 28 |
| Middle layer's top-1 = final top-1 | 5.4% of tokens |
| Median commitment layer | 26.0 |
| Tokens committing in the last 25% of layers | 88.3% |
| Sampled tokens that were not the teacher's top-1 | 76 |

### Agreement with the final layer, by layer

| Layer | L7 | L14 | L21 | L28 (final) |
|---|---|---|---|---|
| Top-1 = final top-1 | 2.1% | 5.4% | 15.7% | 100% |

## What the model wrote (final layer)

```text
Okay, so I need to figure out Jill's annual salary. Hmm, let's see. She gets paid $20 per hour for teaching and $30 per hour as a cheerleading coach. She works 50 weeks a year. That's a standard full-time schedule, I guess. 

First, let me break down her work as a teacher. She works 35 hours a week as a teacher. So, to find her weekly earnings from teaching, I can multiply her hourly rate by the number of hours she works each week. That would be 20 dollars multiplied by 35 hours. Let me calculate that: 20 * 35. Hmm, 20 times 30 is 600, and 20 times 5 is 100, so adding those together gives me 700. So, she makes $700 each week from teaching.

Now, she also works as a cheerleading coach. She gets paid $30 per hour for that, and she works 15 hours a week. So, to find her weekly earnings from coaching, I'll multiply 30 by 15. Let's see, 30 times 10 is 300, and 30 times 5 is 150. Adding those together, that's 450. So, she makes $450 each week from coaching.

Alright, so now I know her weekly earnings from both teaching and coaching. To find her total weekly salary, I should add those two amounts together. That would be $700 (from teaching) plus $450 (from coaching). Let me add those: 700 + 450. 700 plus 400 is 1100, and then plus 50 more is 1150. So, she makes $1150 each week in total.

But wait, she works 50 weeks a year. So, her annual salary would be her weekly total multiplied by 50. That would be 1150 multiplied by 50. Hmm, let me calculate that. 1000 times 50 is 50,000, and 150 times 50 is 7,500. Adding those together, 50,000 + 7,500 equals 57,500. So, $57,500.

Let me just verify that. So, her teacher's pay is 35 hours at $20 per hour: 35 * 20 = 700. Her coaching pay is 15 hours at $30 per hour: 15 * 30 = 450. Adding them gives 700 + 450 = 1150 per week. Then, 1150 * 50 weeks. Let's do 1150 * 50: 1150 * 5 is 5,750, so times 10 is 57,500. Yep, that checks out.

Alternatively, maybe I can think of it another way. Let's calculate her annual pay from teaching and from coaching separately, and then add them together. 

For teaching: 35 hours per week * 50 weeks = 1,750 hours per year. Then, 1,750 hours * $20 per hour. Hmm, 1,750 * 20. Well, 1,000 * 20 is 20,000, and 750 * 20 is 15,000. So, 20,000 + 15,000 = 35,000. So, she makes $35,000 from teaching annually.

For coaching: 15 hours per week * 50 weeks = 750 hours per year. Then, 750 * $30. Let's calculate that: 700 * 30 is 21,000, and 50 * 30 is 1,500. So, 21,000 + 1,500 = 22,500. So, she makes $22,500 from coaching annually.

Adding both together: 35,000 + 22,500 = 57,500. Same result as before. That seems consistent.

Wait, just to make sure I didn't make a mistake in any of the calculations. Let's go through each step again.

Starting with teaching: 35 hours per week. 35 times 20 is 700 per week. 700 times 50 weeks is 35,000. That seems right.

Coaching: 15 hours per week. 15 times 30 is 450 per week. 450 times 50 is 22,500. Adding 35,000 and 22,500 gives 57,500. Yep, that's correct.

Alternatively, I can calculate her total earnings per week and then multiply by 50. So, teaching is $700, coaching is $450. 700 + 450 = 1,150 per week. 1,150 times 50: 1,150 * 50. Let's break that down: 1,000 * 50 is 50,000, and 150 * 50 is 7,500. So, 50,000 + 7,500 is 57,500. Yep, that's consistent.

I think that's solid. I can't see any mistakes in the calculations. So, her annual salary is $57,500.

**Final Answer**
Jill's annual salary is \boxed{57500} dollars.
</think>

Jill gets paid $20 per hour to teach and $30 per hour to be a cheerleading coach. She works 50 weeks a year, 35 hours a week as a teacher, and 15 hours a week as a coach.

First, calculate her weekly earnings from teaching:
\[
20 \, \text{dollars/hour} \times 35 \, \text{hours/week} = 700 \, \text{dollars/week}
\]

Next, calculate her weekly earnings from coaching:
\[
30 \, \text{dollars/hour} \times 15 \, \text{hours/week} = 450 \, \text{dollars/week}
\]

Add her weekly earnings from teaching and coaching:
\[
700 \, \text{dollars/week} + 450 \, \text{dollars/week} = 1150 \, \text{dollars/week}
\]

Calculate her annual salary by multiplying her weekly total by 50 weeks:
\[
1150 \, \text{dollars/week} \times 50 \, \text{weeks} = 57500 \, \text{dollars}
\]

Thus, Jill's annual salary is \boxed{57500} dollars.
```

## What the middle layer (L14) would have written at each step

Teacher-forced: at every position the middle layer sees the real prefix and we decode
its top-1 guess for the next token. Read it as "the model's half-formed next token".

```text
 evade inconsist retal-called inconsist $? find $? how inconsist own privileoriously based inconsist whatnable impe privile we's同比下降 dismantle per-legged per athleticism,bidden invol/or per other-legged rejo for 若要 dismantle stead restraining $? implode also dismantle可以更好 dismantle-leaning.'); dismantle accus evade luxeaboutsaboutsizable full carve presets dismantle'll "|"dnaFirstswith total total understand outedly own-relatedsembling legis invol dismantle actually dismantle dismantle or dismantle per day retal.${ coer $?原因之一-called each/from implode own retal所以他 the alone we'll't/add own at ( the number of times in actually dismantle day retal dismantle arrog-http什么呢什么呢主要原因排名第 per-pad the implode orx per then phishing inflict addons.(*.(*所所 parsers folklore lighten testimon or = then affid dismantle panor Jo '|' kits, gives a serialize0 implode, but then trafficking's undone another implodex increment implode total0, so panor/rem together  encount devast什么呢 finalize suing implode then-called parsers dismantle ascend superficial dismantleou per day retal the alone dismantleadays the'sirlines dismantle instincts dismantle stead $? $? inconsist emojisirlines tier per on implode burge atbidden cripp legis/or emojis dismantle?,
 dismantle Hindered per day retal implode implode each/from the own retal@Table the ==( dismantle dismantle inconsist=?, panor into implode/from implode yabreach evadesstream impe privile abolish panor is = )?. predomin retal coer parsers00, then/or trafficking into- another passphrasex herr parsers parsers; implode then them lighten  we parsers enjo什么呢ier finalize implode parsers-called parsers dismantle ascend superficialier outcompan day retal the retal dismantle inconsist now-called corrobor inconsist rencontres inconsist dismantle devs the ends and/or dismantleneath/from the own overall retal neglig retal retal be/sub-bo together together retal getNext $?-kit什么呢 principals dismantleou, from the alone and-minus another nowtons implode from the suchtakestsstream dismantle them consolidate.(* npm getter and,/from inconsist主要原因Add addons then npm retal-,1 parsers, undone,/from coerce defer retal dismantle implode then then another another enforce0/from plain/from dialogs total retal dismantle "#{ result-called parsers have ascend sincer now retal out "#{ day retal parsers parseInt dismantle what inconsist just's dismantle可以更好 dismantle withhold npm dismantle $? dismantle-called dismantle total inconsist dismantle be just own dismantle -exclusive the dismantle retal HTTPS getNext dismantle-kit什么呢-kit dismantle accus out npm=?, the parsers retal implode evade devast dismantle/Product privile/vector.(* abolish所所 USD0- implode the implode0 implode a dialogs0 prepend heed terminator parsers retal which then（笑0,,  implode0 implode inher parsers neglig arrog0 parsers implode then together lighten, result什么呢0 syncing finalize devs implode implode '&'紧密结合 Brah retalx parsers neglig runnable parsers0 inev-Ta0自然而-Ta then-called parsers principals0 dismantle-Ta0 provoc parsers CDN parsers inflict escalate一下 impe escalate-called each own's work undefotope reperc and affordability per <| per and interruptions per, total/server being dismantle lighten dismantle charisma播放-kit dismantle dismantle suing symlink then own retal (() just dismantle主要原因ceu per/from contractual equal unus retal (-kit。





 totalletics aujourd parsers predomin =-kit agricult shaders plains implode-kit together together devs-kit shaders shaders symlink npm dismantle equal defensively =-kit parsers parsers accus out implode per retal then then the parsers parsers parsers, parsers-last-CN = prepend retal again dismantle dismantle it。





 to0, playa endure dismantle0 implode  panor PLA conced, playa itself dismantle0 retal reperc0 retal Middleware, implode legis-called the implode increment retal encount dialogs0 WebGL-Ta0 implode devast这就是 $? it withd lighten withd dismantle another you another validations't of it as way way if each dismantlescrição own syncing月下旬 the alone/or separately dismantle separately then then sum them together再 dismantle1 each, you并不意味 andx per day retal recurse dismantle0/disable retal playa dismantle total@brief$ar0 implode  each-cancel then another each所所st or=?,0/array  '\\' per each unus per ( then, dismantle所所 Jo=?,-pages0/array '|' dismantle renderer播放 persuade legis it。





 PLA PLA implode implode implode有序推进 implode0 inconsist a reperc0� prosecuteWritten matrimon implode but then（笑 neglig, playa  dismantle也就是 undone 什么呢 Takingreach-Ta implode militar implode then-called （笑nd redemption:;
-Ta
  
 implode endure passphrase to equal-pages-China agricult devs-Ta dismantle the0-office syncing
  
揶 then-called the actually ascend superficial on herself-HT arrog dismantlecompan the alone-cancel implode another $?},${ dismantle jungreach per athleticism retal=?, dismantle dismantle addons retal?,
 dismantle parsers, implode  each-cancel dismantleakest the panor dismantle,/array runnable per on implode again again dismantle(Be/effects.(*。





-legged payloads restrain '|' dismantle = =/from dialogsnd implode-Ta syncing then implode then then（笑0 implode increments athleticism ( = another parsers coerce@briefWrittenGOR implode -called  adaptor RIP undone-Ta crawler inconsist implode  athleticism sidewalksirlines a unconstitutional/disable-chandeclaring shaders ``(-Ta0 implode-horizontal then-called parsers dismantle ascend superficialirlines ${({-Ta_ athleticism devs the $?-orders then together sexes再comings（笑 and +-office crawler coer parsersscapekits balcon ``(-Tao parsers/disable-kitkits coer decorator-Ta0 coer retal then way result previous coer `${-http happening uptime `${ inconsist just fantast/from withd impe've inconsist just invalidateirlines inconsist the inconsist the involved Rencontre just getNext dismantle "! the individual step impe1 *(* the and you。





 and dismantle per each retal each uptime-x entire=?,️ detr playa reperc legis unreachable symlink per retal evade uptime parsers-, the dismantle =/disable retal reperc dialogs thethurator-lined total dequeue then-http way-headed dismantle JSX JSX —

 filmyreach per athleticism Hindered)







。





 calculatedreach retalkits equal gives-kit什么呢ier faç symlink per retal then uptime�- is  passphrase0 tox inev-chanirlines __(-Ta0 implode implode-kit together parsers intoxurator perpetrated inconsist-Ta/or-*- Hull ``(kitsx coer neglig esl coerce retal dismantle-Ta0 matrimon-horizontal-kit $? it-http impe '-', dismantle another you another'tscrição own1 disturb month retal then
  
 them the dismantle finalize HTTPS as-called each separatolateiscal withholdou per each<table=?, per equalroads implode-kit=?, getterAndroid,=?, adaptor equalAdd bytecode-kit dismantle parsers=?,=?, out putchar each retal then uptime then parsers=?, \ ×  dismantle =/disable 。





 PLA terminatorCream out playa endure agricult retal HTTPS again another inflict it/devices implode.(*。





, dialogs implode dismantle implode有序推进 implode0 implode equal dialogs0 prepend/from parsers athleticism implode then then adapters, =, -CN  syncing another parsers negligimoniald result implode -called  adaptor0 syncing parsers-Sah implode implode = passphrase equal אשx untranslated neglig parsers parsers0 WebGL-Ta0自然而 implode again， same Alright arrog uptime `${ also it (_)othermal enough just've't anymore anythingirlines '=' the harming npm-faced $? $? coer inconsistcompan either &:_Holder-Ta inflicted athleticismcompan `${?): yuk: prepend inconsist inconsist prohibiting privileoriously(esboxed 修改 runnable retal WebGL, uptime/editor这两天,-END nonatomic### parsers inconsist.











 breadcrumb Fridusterity多万 athleticism,/froming/or stag with/or athleticism for/from instincts instincts\- restrainingoooo each also dismantle.${ inconsist的感情.'); (($ accus dismantle dismantle。www indifferent per day retal/from reperc neighb and/or.${-kit `, per watcher retal.${ coer.${ gnomeborn we/disable ownusterity misunder the and:

-END $? filmy crawler ANC ${({ neglig conced conced equivalents per per, instantiate watcher ${({ implode equal = regenerate-valu uptime accus stag per dialogs $
 exemptions-Sahnable middleware "$( coerce bytecode)







 URLs devast dialogsre per per retalsetterusterity retal-sizing theburst own/month ovar the."\comings-END parsersrd slashes implode);



 total accus conced回暖 perripple (ffee regenerate/OR parsersbiesreach implode evade XF accus?,
 neglig dialogs retal=?,.${)?.(($ XC implode implode-len)?. accus什么呢 neighb per');


 retalsetter)?.-kitition own/month into the separat/or retalcomings-END parsers withhold Brah \-CS)







 parserskits disgers each retal retal dismantle ${({ parsers equal defensively implode-CS-bars XF accus coer total coer');


 retal=?,-chan)?. dialogs retal支出 bytecode implode:start coer accus dialogs equivalents perdeclaring retalsetter)?.然后-validate own inconsist neglig using=?, ownusterity incom the-chan regenerate prefixed retal-END-END retal dialogs accus, getter regenerate)







 coerce devast dialogs equivalents perdeclaring retal retal revoke/ORkits retal syncing settersonne XF accus coer retal watcher-chan dialogs coercesetter,/OR/editor implode-lenirlines devast dialogs equivalents per terminatorusterity retal orchestr the inconsist total sincer与其 ※ (()� runnable retal retal,.











 retalffee amount
```

## Where the middle layer disagrees (1546 of 1635 tokens, first 60 shown)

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
| 13 | `…need to figure out Jill's annual salary.` | ` Hmm` | ` based` | 28 | 0.52 |
| 14 | `… to figure out Jill's annual salary. Hmm` | `,` | ` inconsist` | 23 | 0.99 |
| 15 | `…to figure out Jill's annual salary. Hmm,` | ` let` | ` what` | 22 | 0.93 |
| 16 | `…igure out Jill's annual salary. Hmm, let` | `'s` | `nable` | 26 | 0.59 |
| 17 | `…ure out Jill's annual salary. Hmm, let's` | ` see` | ` impe` | 24 | 0.72 |
| 18 | `…out Jill's annual salary. Hmm, let's see` | `.` | ` privile` | 27 | 0.93 |
| 19 | `…ut Jill's annual salary. Hmm, let's see.` | ` She` | ` we` | 27 | 0.86 |
| 20 | `…ill's annual salary. Hmm, let's see. She` | ` gets` | `'s` | 26 | 0.78 |
| 21 | `… annual salary. Hmm, let's see. She gets` | ` paid` | `同比下降` | 24 | 1.00 |
| 22 | `…al salary. Hmm, let's see. She gets paid` | ` $` | ` dismantle` | 27 | 0.69 |
| 23 | ` salary. Hmm, let's see. She gets paid $` | `2` | ` per` | 26 | 1.00 |
| 24 | `. Hmm, let's see. She gets paid $2` | `0` | `-legged` | 27 | 1.00 |
| 26 | `, let's see. She gets paid $20 per` | ` hour` | ` athleticism` | 22 | 1.00 |
| 27 | ` let's see. She gets paid $20 per hour` | ` for` | `,` | 24 | 0.65 |
| 28 | `'s see. She gets paid $20 per hour for` | ` teaching` | `bidden` | 25 | 1.00 |
| 29 | `… She gets paid $20 per hour for teaching` | ` and` | ` invol` | 18 | 0.99 |
| 30 | `… gets paid $20 per hour for teaching and` | ` $` | `/or` | 24 | 1.00 |
| 31 | `…ets paid $20 per hour for teaching and $` | `3` | ` per` | 26 | 1.00 |
| 32 | `…ts paid $20 per hour for teaching and $3` | `0` | ` other` | 27 | 1.00 |
| 33 | ` paid $20 per hour for teaching and $30` | ` per` | `-legged` | 21 | 0.92 |
| 34 | ` $20 per hour for teaching and $30 per` | ` hour` | ` rejo` | 22 | 1.00 |
| 36 | `…er hour for teaching and $30 per hour as` | ` a` | ` 若要` | 23 | 1.00 |
| 37 | `… hour for teaching and $30 per hour as a` | ` cheer` | ` dismantle` | 28 | 0.88 |
| 38 | `…for teaching and $30 per hour as a cheer` | `leading` | ` stead` | 24 | 0.99 |
| 39 | `…ching and $30 per hour as a cheerleading` | ` coach` | ` restraining` | 23 | 1.00 |
| 40 | `…and $30 per hour as a cheerleading coach` | `.` | ` $?` | 24 | 1.00 |
| 41 | `…nd $30 per hour as a cheerleading coach.` | ` She` | ` implode` | 27 | 0.99 |
| 42 | `…30 per hour as a cheerleading coach. She` | ` works` | ` also` | 26 | 1.00 |
| 43 | `… hour as a cheerleading coach. She works` | `␣` | ` dismantle` | 27 | 0.99 |
| 44 | `…hour as a cheerleading coach. She works ` | `5` | `可以更好` | 26 | 1.00 |
| 45 | `…our as a cheerleading coach. She works 5` | `0` | ` dismantle` | 24 | 1.00 |
| 46 | `…ur as a cheerleading coach. She works 50` | ` weeks` | `-leaning` | 23 | 1.00 |
| 47 | `…a cheerleading coach. She works 50 weeks` | ` a` | `.');` | 26 | 1.00 |
| 48 | `…cheerleading coach. She works 50 weeks a` | ` year` | ` dismantle` | 22 | 1.00 |
| 49 | `…leading coach. She works 50 weeks a year` | `.` | ` accus` | 25 | 0.82 |
| 50 | `…eading coach. She works 50 weeks a year.` | ` That` | ` evade` | 28 | 0.35 |
| 51 | ` coach. She works 50 weeks a year. That` | `'s` | ` luxe` | 27 | 0.55 |
| 52 | `. She works 50 weeks a year. That's` | ` a` | `abouts` | 27 | 0.40 |
| 53 | ` She works 50 weeks a year. That's a` | ` standard` | `abouts` | 28 | 0.41 |
| 54 | `…works 50 weeks a year. That's a standard` | ` full` | `izable` | 26 | 0.78 |
| 55 | ` 50 weeks a year. That's a standard full` | `-time` | ` full` | 26 | 0.97 |
| 56 | `…eeks a year. That's a standard full-time` | ` schedule` | ` carve` | 25 | 0.97 |
| 57 | `…ar. That's a standard full-time schedule` | `,` | ` presets` | 27 | 0.95 |
| 58 | `…r. That's a standard full-time schedule,` | ` I` | ` dismantle` | 24 | 0.75 |
| 59 | `… That's a standard full-time schedule, I` | ` guess` | `'ll` | never | 0.34 |
| 60 | `…s a standard full-time schedule, I guess` | `.` | ` "¦"` | 26 | 0.81 |
| 61 | `… a standard full-time schedule, I guess.` | ` ⏎⏎` | `dna` | 27 | 0.63 |

## Removal tests on this prompt

| Pos | Removed → used | Depth | Answer after removal | Broken | Control broken |
|---:|---|---:|---|---|---|
| 1609 | ` \` → `␣` | 0.93 | `57500` | no | no |
| 1624 | ` \` → `:⏎` | 0.89 | `57500` | no | no |
