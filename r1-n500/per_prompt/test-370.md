# test-370 — ✅ correct

**Gold** `320` · **Predicted** `320` · **Tokens** 2589 · **Layers** 28 · [token table](test-370.csv) · [all prompts](README.md)

**Question**

> A hand-painted wallpaper costs $400 at the market. A DIY will saves 20% after considering the materials cost. If Ethan made his own hand-painted wallpaper, how much was the total cost?

## Middle vs final layer

| | |
|---|---|
| Middle layer | 14 of 28 |
| Middle layer's top-1 = final top-1 | 11.8% of tokens |
| Median commitment layer | 25.0 |
| Tokens committing in the last 25% of layers | 82.9% |
| Sampled tokens that were not the teacher's top-1 | 280 |

### Agreement with the final layer, by layer

| Layer | L7 | L14 | L21 | L28 (final) |
|---|---|---|---|---|
| Top-1 = final top-1 | 6.9% | 11.7% | 23.2% | 100% |

## What the model wrote (final layer)

```text
Okay, so Ethan wants to make his own hand-painted wallpaper, and he heard that a DIY approach can save him some money compared to buying it at the market. The market price is $400, and the DIY saves 20% after considering the materials cost. Hmm, I need to figure out how much the total cost would be if Ethan decides to do it himself. 

First, let me try to understand what the question is asking. It says that the DIY saves 20% after materials cost. Wait, does that mean that 20% is the saving, or is 20% the amount saved? I think it's the latter—20% is the amount saved. So, if the original cost is $400, and he saves 20% by doing a DIY, then the total cost would be 80% of the original price. 

Let me write that down. If the original cost is $400, and he saves 20%, then the new cost is 100% - 20% = 80% of $400. So, I need to calculate 80% of 400. 

To compute that, I can convert 80% into a decimal, which is 0.80, and then multiply it by 400. So, 0.80 * 400. Let me do that multiplication. 0.8 times 400... Hmm, 0.8 times 400 is the same as 400 times 0.8. 

I can think of 400 times 0.8 as 400 divided by 5, because 0.8 is 4/5. So, 400 divided by 5 is 80. Wait, no, that would be 400 divided by 5 is 80. But 0.8 times 400 is 320. Wait, hold on, that doesn't make sense because 0.8 times 400 is 320. But if you divide 400 by 5, that's 80, which is 20% of 400. So, perhaps I made a mistake in the initial calculation.

Wait, no. Let me clarify. If the original price is $400, and he saves 20%, the total cost is the original price minus the savings. So, savings are 20% of 400, which is 0.20 * 400. Let me compute that. 0.20 * 400 is 80. So, the savings are $80. Therefore, the total cost for the DIY version is 400 minus 80, which is 320. 

But hold on, the problem says "DIY will save 20% after considering the materials cost." Hmm, does that mean the savings is 20% of the materials cost? Or is it 20% off the original price? The wording is a bit ambiguous. Let me read it again: "A DIY will saves 20% after considering the materials cost." 

Hmm, maybe I misinterpreted it. Perhaps the savings is 20% after considering the materials cost, meaning that the materials cost is 20% of the original price? Or perhaps the savings is 20% of the materials cost? 

Wait, the original price is $400, which includes both the materials and labor cost. If Ethan does a DIY, he might save on the materials cost, which is a certain percentage. The problem says "saves 20% after considering the materials cost." Maybe it's implying that the materials cost is 20% of the original price, so when he makes it himself, he only pays for labor, which is 80% of the original price. 

So, in that case, the materials cost would be 20% of 400, which is 80, so labor cost is 400 minus 80, which is 320. Therefore, the total cost would be $320. 

But wait, another interpretation could be that he saves 20% on the total cost by doing DIY. So, instead of paying full price, he pays 80% of it. So, 80% of 400 is 320. So, either way, whether the savings is 20% on the materials cost or 20% on the total cost, the result is the same. 

Wait, but if the materials cost is 20% of the original price, then the labor cost is 80% of 400, which is 320. So, whether the savings is on materials or on the total, it seems the total cost becomes 320. 

Alternatively, if the savings is 20% on the original total price, then the total cost is 400 minus 80, which is 320. So, regardless of how you interpret it, the total cost seems to be 320. 

But let me make sure. Let's parse the sentence again: "A hand-painted wallpaper costs $400 at the market. A DIY will saves 20% after considering the materials cost. If Ethan made his own hand-painted wallpaper, how much was the total cost?"

So, "saves 20% after considering the materials cost." So, perhaps the savings is 20% after subtracting the materials cost. So, if the materials cost is, say, x, then the labor cost is 400 - x, and the savings is 20% of something. Hmm, the wording is a bit unclear. 

Wait, maybe it's saying that by considering the materials cost, he can save 20%. So, perhaps the materials cost is 20% of the original price, so he only pays 80% for labor. So, materials cost is 20% of 400, which is 80, so labor is 320, so total cost is 320. 

Alternatively, if the savings is 20% of the original price, then he pays 80% of 400, which is 320. So, either way, 320. 

Wait, but is 20% of the materials cost or 20% of the total cost? The problem says "saves 20% after considering the materials cost." So, maybe the savings is 20% on top of the materials cost. Hmm, perhaps.

Wait, let's think differently. Suppose the original price is 400, which includes both materials and labor. If Ethan does a DIY, he can save on the materials cost. So, the savings is 20% of the materials cost. So, if the materials cost is, say, m, then the savings is 0.2m. Therefore, the total cost would be (original price) - (savings) = 400 - 0.2m. But we don't know the value of m. 

Alternatively, if the savings is 20% of the original price, which is 80, then the total cost is 320. But the problem says "after considering the materials cost," so perhaps the savings is 20% of the materials cost. But without knowing the materials cost, we can't compute the savings. Hmm, this is confusing.

Wait, maybe the problem is worded such that "DIY will save 20% after considering the materials cost." So, maybe the savings is 20% on the original price, regardless of the materials cost. So, 20% off the original price, making the total cost 320. 

Alternatively, perhaps the materials cost is 20% of the original price, so 80, and then the labor cost is 400 - 80 = 320. So, total cost is 320. So, in both interpretations, whether the savings is 20% on the total price or on the materials cost, the total cost is 320. 

Wait, maybe I can approach it another way. Let me consider that if the materials cost is 20% of the original price, then the materials cost is 80, and the labor cost is 400 - 80 = 320. So, if Ethan makes it himself, he only pays for labor, which is 320. 

Alternatively, if he can save 20% on the materials cost, but the original materials cost is part of the 400. Wait, perhaps the original price is 400, which is materials plus labor. If he does a DIY, he can save 20% on the materials cost, so the materials cost becomes 0.8 times the original materials cost. So, let me denote materials cost as M and labor cost as L, so M + L = 400. If he can save 20% on materials, he pays 0.8M, and then the total cost is 0.8M + L. 

But we don't know the original materials cost or labor cost. So, without more information, we can't compute the exact savings. But the problem states that "DIY will saves 20% after considering the materials cost." So, perhaps the savings is 20% of the total price. So, 20% of 400 is 80, so total cost is 320. 

Alternatively, maybe the savings is 20% on the materials cost, but since we don't know M, we can't compute it. So, unless the problem gives more information, it's ambiguous. But since the problem is asking for the total cost, and it's multiple choice or something, but since it's not, I need to make an assumption.

Wait, in the original problem statement, it just says "A hand-painted wallpaper costs $400 at the market. A DIY will saves 20% after considering the materials cost. If Ethan made his own hand-painted wallpaper, how much was the total cost?" 

So, perhaps the savings is 20% on the original price, so the total cost is 80% of 400, which is 320. So, the answer is $320.

Alternatively, if the savings is 20% on the materials cost, and the materials cost is part of the 400. But since we don't know how much the materials cost is, we can't compute it. So, perhaps the intended interpretation is that the savings is 20% on the total price, so 80 is saved, making the total cost 320.

Alternatively, maybe the materials cost is 20% of the original price, so 80, and the labor cost is 400 - 80 = 320, so the total cost is 320. Either way, the total cost is 320.

So, I think the answer is $320.

**Final Answer**
The total cost for Ethan to make his own hand-painted wallpaper is \boxed{320} dollars.
</think>

The original cost of a hand-painted wallpaper is $400. A DIY approach saves 20% after considering the materials cost. To determine the total cost for Ethan to make his own wallpaper, we need to calculate 80% of the original price since he saves 20%.

First, we convert 80% to a decimal, which is 0.80. Then, we multiply this by the original price:

\[
0.80 \times 400 = 320
\]

Thus, the total cost for Ethan to make his own hand-painted wallpaper is \boxed{320} dollars.
```

## What the middle layer (L14) would have written at each step

Teacher-forced: at every position the middle layer sees the real prefix and we decode
its top-1 guess for the next token. Read it as "the model's half-formed next token".

```text
 testimon inconsist retal-called's to project replic own kla conglomer coerirlinesirlines inconsist inconsist/her reperc reperc reperc glacystone be privile/her amount-priced troch others/rem T.(* reperc=?, implode amount=?, of going upfront price conced for but/or=?, essentials implode划算 parsers inconsist on neighb troch cost incons parsers implode inconsist this'll $? know $? how to Actually actual amount-effective be when someone's to instead a instead sucht justFirst dislikes we parsers understand understand understand how ******************************************************************************
 actualnaires incent "|" we is $? (_) coer inconsist implode implode parsers inconsist on neighb incons $? means inconsist what this?!

什么呢（笑。





 parsers part of part amount implode but simply it parsers parsers undone being actual that against not know it just just samemostffectidd inconsist of the amount that against because-called if you original price cost playa curses不具备 conced, then you/she against太多了 parsers inconsist on using it similar-China thenalted amount amount of be something pleinth of of the original  '=', which but us '%' down ******************************************************************************
 untrue:

 you originality of anythingclidean-away conced, then you/her implode RIP parsers inconsist then it amount valueainting dialogsbreakerst0- of widen parsersally inconsistened/fromirlines parsers out of the崭omethingour. which-called if'll to find/disable拿出 parsers out of the parsers recurse lighten. getNext\ this the playa you'll use the-httpem to of a coer: then then just dismantle plein代表着 ( ( then then use/add to the parsers recurse lighten. then-called the dialogs matrimon go ( ( lighten inconsistiter conced = then phishing mentally itakest低迷 getNext npm─ istimes kits recurse lighten =  devast  panor matrimon is is  parsersx conced, a same thing什么呢 dismantle itselfth, a implode regenerate just implode because  dismantle't of the traffickingx- =  implode parsers Jo ( a repercx conced, resembl the dismantle inconsist retal it '|'-seatoller is a repercthationallyths implode implode the dialogsth undone = by the parsersx parsers什么呢 dismantleth-floor coer this kidding it-http-http the什么呢x-, by  dismantlex/fromkits0, then this。





-seat do is kits recursecl = a什么呢 the unreachable, because implode this coer∬ this ******************************************************************************
 matrimon necessarily sense because it。< parsersdoing is the parsersitercl = something什么呢 a,, but what you're them _('s conced, the parsers inconsist then luxe impe什么呢 dismantle = dismantle Replica a什么呢 syncing inconsist of the theier unreachable. soustral justircraft dismantle inconsistirlines inconsist the Diễn Diễn-desc implode devast__:! there you instead/disable when you original, of anything YA conced conced, then you/she inconsist yyyy inconsist inconsist then amount amountlegg just sameity plus playa amount oneself so implode if = actually conced conced inconsist of the runnable finalize conced npm which itself：<什么呢 parsersightedhoodherent lightenirlines total conced = thendna again this/disable getNext所所dnadoing ClairUSB entire militariter conced = indeed什么呢 arrog out then-called if actual amount actually superficial inflicted out then flushed the total amount ofbidden entire inconsist^K-chan preval WebGL conced \ coer dismantleMount recreate which now：< parsers or finalize légère then but what conced, this actual's sustaining theic mann exon diligent conced parsers inconsist on neighb troch cost incons implode meaning, not this意思什么呢 only themselves going preval itself inconsist on the entire inconsist parsers or just there just单纯的 conced inconsist of� conced price equivalent如果是 only Diễn Diễn inconsist,. but phishing '&'.§ again '&' "1 neglig-China-chan inconsist implode implode inconsist再生 neighbsexual cost hovered-playing意思是 that, it you dismantle $" Diễn just maybe you entire = parsers preval parsers inconsist on inconsiststood cost implode-playing meaning that dialogs entire incons itself somehow（笑 parsers tooltips of the total $ minus or other, entire implode parsers-chan sucht inconsist on the entire inconsist parsers or \ devast if Diễn and of Diễn YA conced conced, so already includes the original implode/or,seeing but you's a just glac then/she EITHER parsers/fromses inconsist XO but parsers parsers parsers amount of but only's that the the inconsist inconsist parsers inconsist on neighb implode actual dismantle-playing meaning they just a that Республик entire fetching itself somehow（笑 matrimon inconsist of the entire $所以他 or-called you/her \

 own conflic parsers/she划算obookudging and which parsers parsers parsers parsers part of the original $ JVM then but-called if case ******************************************************************************
 retal if actual fetchingainting be playa dialogs dismantle inconsist of the什么呢 légère conced prepend which itself：<什么呢 parsers out but-called and per dialogs dialogs itself conced - coer parsers parsers夺得也就是 again：< parsers part implodestringstream then-Version the actual amount of be parsers upfront to,, then if what conced this勠 of be that ******************************************************************************
/she neighb-chan parsers inconsist on the entire incl of choosing a glac instead-called you of being +=
 runnable-valid instead/she实际行动多余的 parsers of of the  then-called if–

 parsers' of the what what conced = what什么呢 the,, then-called if way parch you you actual is either "! matrimon inconsist on the original inconsist ethers simply单纯的 matrimon inconsist on the actual incl抑 it same result either same result but but conced if if you only fetching is indeed可以更好 caf inconsist of the entire,所以他 then it actual ( remaining parsers dialogs parsers part of the npm predomin conced Hive which is the什么呢 theournament. then-called if you actual = parsers the inconsist just the entire total it just that same amount of a dialogs or out. unless but, if you entire = parsers preval matrimon inconsist on the entire southwestern inclobook then it actual itself of parsers什么呢ier conced \ parsers matrimon parsers DOC which again a parsers a.. so-called if seeming the you're it, there amount either of to either either什么呢 légère out. unless\ what hashtags another sure issuer if you escalate tooltips Diễn that npm–

1 neglig harming curses coer reperc realloc stag conced conced conced emojis dismantle botsingly-too inconsist untranslated implode implode matrimon inconsist再生 inconsist Usuarios Usuarios incons-playing implode coer Tried queued own carve harming suchtirlines avi slashes conced $?/is actualator-effective `${-called before1 the inconsist ';' parsers inconsist on inconsist dismantle entire escalate-playing meaning-called what you entire = parsers parsers matrimon inconsist of inconsisted的那个 cost escalate parsers or-called you you original fetching itself parsers say playa playa 请求 then it actual cost remaining parsers dialogs ancest conced WebGL npm-leaning then/or actual implode whatever parsers parsers inconsist of the else like, whatodoremeld Diễnmeld,. but but scen if you just just that (_) virtuestood actual incons parsers parsers/she’t inflicted preval passphrase inconsist then-called if there entire fetching itself somehow playa划算 inconsist of the entire price minus or-called/she划算obook runnable parsers or ofbidden and then-called if fetching itself playa dialogs
     
 WebGL of the runnable SQLite conced npm which is：<什么呢 parsers0 then adaptor is part adaptor part implode(inst then-called = incl parsers parsers or.. then if, you you entire = parsers preval implode inconsist on the entire value parsers then it/she runnable什么呢 parsers of of the carve SQLite conced \ which again：<什么呢 the,. but-called if way retal either adaptor militar hashtags is implode if conced if if there sábado XF inconsist of the entire hovered parsers other otherwise matrimon inconsist of the entire incl parsers just Diễn's sustaining the only implode implode passphrase inconsist再生 neighb devast other implode nonatomicustral implode if you entire = something-chan matrimon/disable of the of already already inconsist再生 or如果是 but there but orchestr if "["勠 about ways if you only price of playa可以更好 conced conced conced and already the the implode/or, then you ..."

 only just inconsist then/she’t negotiate both cost inconsist(es but implode if actual = hovered dialogs
     
 inconsist of the entire inconsist parsers then-called if you actual fetching is parsers say playa playa value then the actual = going parsers parseIntustral-grey  then implode dialogs actual = of be the parsers1 parsers /+ the parsers = =℠ matrimon
   
 conced \ enums requester implodenable accus  then this know passphrase know how actual of the ( unless if, if you actual = parsers preval parsers inconsist of the entire coer parsers then parsers Diễn-Ta parsers out then it actual = of either什么呢00. but this actual's that the inconsist dismantle actual escalate"math meaning-called there entire = parsers-chan matrimon/disable of the entire inconsist parsers instead it a how actual escalate, it dismantle't unless the actual1 unless, unless is a impe unless-playing if you only's simplyed differently Diễn checkboxes the slogans ineligible exon implode-chan enums inconsist on neighb devast entire dismantle implode inconsist-called you instead entire = something dialogs passphrase inconsist of the entireffee parsers butx the actual implode complic but-called if dialogs "|" inconsist of knocks entire value purely which Diễn whole amount (() (() or0 only but but, if there entire inconsist parsers parsers可以更好 parsers inconsist of the entire price parsers Diễn-called什么呢 parsers part but/or。





 actual-related parsers parsers-chan whatever conced npm npm matrimon parsers揶 runnableirlines the0. so-called the = = either parsers or,, again-called if case case, except you actual = either单纯的 matrimon faç on the entire or or other the entire inconsist parsers it same amount of either-chan légère out.

.

 but ridic if you just’t npm as way incent if you HTTPS the ******************************************************************************
 you entire incons)$_ somehow dialogs parsers inconsist of the total price minus then it actual fetching itself playa dialogs parsers' then/or other-related-bottom אש-chan whatever conced npm npm matrimon dismantle = runnableirlines légèreunch. then-called the you's afore somehow conflic would/she Tweets EITHER terminator and thus amount parsers parsers or out \ then if, if you/she’t inconsist preval XF inconsist on the entire inconsist parsers then only actual value inconsist itself parsers of the original \

 uploads conced uploads only \

 if there onlyity of actually可以更好 conced conced only but already the fetching1, but you/she only just inconsist then/she’t inconsist/disable athleticism inconsist on the entire inconsist再生 then (?, actual inconsist itself a（笑 getters׳i the original value inconsist implode then-called if hashtags "@" npm1ainting either和个人/or-related, either cryst then-called = = =-chan dismantle
   
 conced conced then you/she’t inconsist parsers enums inconsist on the inconsist then/she/rem什么呢 implodeonto( or then then
     
 rest = of parsers parsers enums=?, dives + a coer then. this know passphrase necessarily how actual or dismantle WebGL the, cushions unless-called it a,, it dismantle't unless the actual runnable1 unless it only's that runnable the geht tox conced inconsist implode enums inconsist on neighb implode actual dismantle-playing meaning implode if there entire = simply parsers matrimon inconsist of the entire, parsers or-called if–

 parsers risking of the parsersier conced, itself什么呢 parsers, then-called = of either dialogs00. result if, if you entire = parsers-chan inconsist inconsist of the entire inconsist parsers but it it're AJAX know how and it only'tthing the. unless implode if there Diễn's us,, it just a whether unless it it only's Diễn/rem a actual,, it it's a-choice options otherwise else escalatechers it's a a jQuery dismantle to somewhere sure $? about abolish ridic if the Diễn,,, sábado'sifies sustaining the neglig concedmarkdown coer reperc coer curses conced conced conced harming Республик bots slashes (_) ineligible exon implode enums parsers inconsist再生 neighb Usuarios Республикirlines-playing implode coer Tried queued ownredo conglomerim recre avi avi conced $?/is actual WRONG-effective ( without-called if you entire = either preval parsers inconsist of the entire southwesternobook but-called actual = of either dialogs parsers0 of the what what conced what which is the什么呢00. but-called if actual answer either upfront to,,但是, if you Diễn = parsers-chan passphrase inconsist of the entire inconsist parsers then/or Diễn inconsist itself parsers of the original אש dismantle conced conced then if there're passphrase know how they $? actual provoc itself actual it can't unless the. unless ~( if there only sparking matrimon that ******************************************************************************
 entire = parsers preval parsers inconsist of the entire outright parsers or-called parsers parsers = the by then \

 totality parsers dialogs only total. but, if you entire inconsist parsers simply preval parsers inconsist of the entire predomin parsers then-called什么呢 parsers = then/or rest-related parsers parsers-chan whatever conced npm npmirlines parsers揶 runnable titular part out. which-called total = parsers either parsers without.. then way😂 it answer = is either npm "[" out, `${-called if've it answer answer either upfront légère,, npm?): nostalg escalate escalateodore amount ofbidden's/from,— ownirlines camarimirlinesirlines(esboxed� runnable dismantle
   
 withhold.

, javax nonatomic###odore and of being coer prohibitingic PP inconsist,…

 copyrights原因之一 conced, given (_) inconsist hashtags implode inconsist parsers inconsist on neighbirlines sameirlines parsers thereforefu whether amount amount ofbidden's/from-made ownmanda inconsist we retal)?.:

/rem parsers parsers of of the original  of it/her herselfocirlineswardieborn we先把 the parsersic' of/from coer unusas isoriously-Ta uptimeertzout ( then, we use the value the original value of:

[
 $? parsers go( ( \/OR stag recurse neglig =-Sah parsers00 \ dialogs₋ retalforth the amount amount ofbidden's/from Foo own monstr queuedigirlines recurse(es (()-chan-chan dismantle筹集"math.

.


```

## Where the middle layer disagrees (2284 of 2589 tokens, first 60 shown)

| Pos | Context | Final layer wrote | Middle layer guessed | Commit layer | Teacher prob |
|---:|---|---|---|---:|---:|
| 0 | `␣` | `Okay` | ` testimon` | 24 | 0.67 |
| 1 | `Okay` | `,` | ` inconsist` | 26 | 1.00 |
| 2 | `Okay,` | ` so` | ` retal` | 22 | 0.92 |
| 3 | `Okay, so` | ` Ethan` | `-called` | never | 0.33 |
| 4 | `Okay, so Ethan` | ` wants` | `'s` | 23 | 0.73 |
| 6 | `Okay, so Ethan wants to` | ` make` | ` project` | 25 | 0.94 |
| 7 | `Okay, so Ethan wants to make` | ` his` | ` replic` | 25 | 1.00 |
| 9 | `Okay, so Ethan wants to make his own` | ` hand` | ` kla` | 25 | 1.00 |
| 10 | `…kay, so Ethan wants to make his own hand` | `-p` | ` conglomer` | 23 | 1.00 |
| 11 | `…y, so Ethan wants to make his own hand-p` | `ainted` | ` coer` | 28 | 1.00 |
| 12 | `…Ethan wants to make his own hand-painted` | ` wallpaper` | `irlines` | 27 | 1.00 |
| 13 | `…s to make his own hand-painted wallpaper` | `,` | `irlines` | 28 | 0.44 |
| 14 | `… to make his own hand-painted wallpaper,` | ` and` | ` inconsist` | 28 | 0.67 |
| 15 | `…make his own hand-painted wallpaper, and` | ` he` | ` inconsist` | 26 | 0.78 |
| 16 | `…e his own hand-painted wallpaper, and he` | ` heard` | `/her` | never | 0.32 |
| 17 | `…own hand-painted wallpaper, and he heard` | ` that` | ` reperc` | 18 | 0.97 |
| 18 | `…and-painted wallpaper, and he heard that` | ` a` | ` reperc` | never | 0.11 |
| 19 | `…d-painted wallpaper, and he heard that a` | ` DIY` | ` reperc` | 28 | 0.98 |
| 20 | `…inted wallpaper, and he heard that a DIY` | ` approach` | ` glac` | 25 | 0.31 |
| 21 | `…lpaper, and he heard that a DIY approach` | ` can` | `ystone` | 28 | 0.68 |
| 22 | `…er, and he heard that a DIY approach can` | ` save` | ` be` | 23 | 1.00 |
| 23 | `…nd he heard that a DIY approach can save` | ` him` | ` privile` | never | 0.37 |
| 24 | `…e heard that a DIY approach can save him` | ` some` | `/her` | 26 | 0.84 |
| 25 | `…rd that a DIY approach can save him some` | ` money` | ` amount` | 22 | 1.00 |
| 26 | `…t a DIY approach can save him some money` | ` compared` | `-priced` | never | 0.23 |
| 27 | `…pproach can save him some money compared` | ` to` | ` troch` | 24 | 1.00 |
| 28 | `…oach can save him some money compared to` | ` buying` | ` others` | 23 | 1.00 |
| 29 | `…n save him some money compared to buying` | ` it` | `/rem` | 27 | 0.72 |
| 30 | `…ave him some money compared to buying it` | ` at` | ` T` | 27 | 0.89 |
| 31 | `… him some money compared to buying it at` | ` the` | `.(*` | 26 | 1.00 |
| 32 | `… some money compared to buying it at the` | ` market` | ` reperc` | 24 | 1.00 |
| 33 | `…oney compared to buying it at the market` | `.` | `=?,` | 27 | 1.00 |
| 34 | `…ney compared to buying it at the market.` | ` The` | ` implode` | 24 | 0.80 |
| 35 | `…compared to buying it at the market. The` | ` market` | ` amount` | 28 | 0.67 |
| 36 | `…d to buying it at the market. The market` | ` price` | `=?,` | 23 | 0.97 |
| 37 | `…uying it at the market. The market price` | ` is` | ` of` | 22 | 0.94 |
| 38 | `…ng it at the market. The market price is` | ` $` | ` going` | 25 | 0.99 |
| 39 | `… it at the market. The market price is $` | `4` | ` upfront` | 26 | 1.00 |
| 40 | `…it at the market. The market price is $4` | `0` | ` price` | 26 | 1.00 |
| 41 | `…t at the market. The market price is $40` | `0` | ` conced` | 26 | 1.00 |
| 42 | ` at the market. The market price is $400` | `,` | ` for` | 27 | 0.90 |
| 43 | ` the market. The market price is $400,` | ` and` | ` but` | 27 | 0.79 |
| 44 | ` market. The market price is $400, and` | ` the` | `/or` | 28 | 0.56 |
| 45 | `. The market price is $400, and the` | ` DIY` | `=?,` | 28 | 0.66 |
| 46 | ` The market price is $400, and the DIY` | ` saves` | ` essentials` | 26 | 0.83 |
| 47 | ` market price is $400, and the DIY saves` | `␣` | ` implode` | 27 | 0.95 |
| 48 | ` price is $400, and the DIY saves ` | `2` | `划算` | 26 | 1.00 |
| 49 | ` is $400, and the DIY saves 2` | `0` | ` parsers` | 26 | 1.00 |
| 50 | ` $400, and the DIY saves 20` | `%` | ` inconsist` | 27 | 0.87 |
| 51 | `400, and the DIY saves 20%` | ` after` | ` on` | 23 | 0.97 |
| 52 | `00, and the DIY saves 20% after` | ` considering` | ` neighb` | 21 | 0.97 |
| 53 | `… and the DIY saves 20% after considering` | ` the` | ` troch` | 27 | 0.95 |
| 54 | `… the DIY saves 20% after considering the` | ` materials` | ` cost` | 24 | 1.00 |
| 55 | `…aves 20% after considering the materials` | ` cost` | ` incons` | 23 | 1.00 |
| 56 | `…20% after considering the materials cost` | `.` | ` parsers` | 22 | 1.00 |
| 57 | `…0% after considering the materials cost.` | ` Hmm` | ` implode` | 28 | 0.90 |
| 58 | `…fter considering the materials cost. Hmm` | `,` | ` inconsist` | 22 | 1.00 |
| 59 | `…ter considering the materials cost. Hmm,` | ` I` | ` this` | 26 | 0.56 |
| 60 | `…r considering the materials cost. Hmm, I` | ` need` | `'ll` | 20 | 0.99 |
| 61 | `…sidering the materials cost. Hmm, I need` | ` to` | ` $?` | 16 | 1.00 |

## Removal tests on this prompt

| Pos | Removed → used | Depth | Answer after removal | Broken | Control broken |
|---:|---|---:|---|---|---|
| 1025 | ` which` → ` so` | 0.21 | `320` | no | no |
| 1214 | ` say` → ` let` | 0.36 | `320` | no | no |
| 1496 | ` if` → ` let` | 0.14 | `320` | no | no |
| 1791 | ` way` → ` angle` | 0.36 | `320` | no | no |
| 2301 | ` how` → ` the` | 0.39 | `320` | no | no |
