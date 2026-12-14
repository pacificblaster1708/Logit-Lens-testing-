# test-24 — ✅ correct

**Gold** `26` · **Predicted** `26.00` · **Tokens** 2680 · **Layers** 28 · [token table](test-24.csv) · [all prompts](README.md)

**Question**

> Kyle bought last year's best-selling book for $19.50. This is with a 25% discount from the original price. What was the original price of the book?

## Middle vs final layer

| | |
|---|---|
| Middle layer | 14 of 28 |
| Middle layer's top-1 = final top-1 | 7.8% of tokens |
| Median commitment layer | 26.0 |
| Tokens committing in the last 25% of layers | 85.0% |
| Sampled tokens that were not the teacher's top-1 | 201 |

### Agreement with the final layer, by layer

| Layer | L7 | L14 | L21 | L28 (final) |
|---|---|---|---|---|
| Top-1 = final top-1 | 4.1% | 7.8% | 19.5% | 100% |

## What the model wrote (final layer)

```text
Alright, so Kyle bought this really popular book that was originally last year's best-seller. He paid $19.50 for it, but that's after a 25% discount. Hmm, I need to figure out what the original price of the book was before the discount was applied. Okay, let me think about how to approach this.

First off, I know that a 25% discount means Kyle paid 75% of the original price. Because if something is discounted by 25%, you subtract that 25% from 100%, leaving you with 75%. So, if I can find out what 75% of the original price is, that should equal $19.50. Then, I can work backwards to find the original price.

Let me write that down. Let's denote the original price as \( P \). Then, after a 25% discount, Kyle paid 75% of \( P \). So, mathematically, that would be:

\( 0.75 \times P = 19.50 \)

Alright, so now I need to solve for \( P \). To do that, I can divide both sides of the equation by 0.75. That should isolate \( P \) on one side and give me the original price.

So, let's do that:

\( P = \frac{19.50}{0.75} \)

Hmm, okay, let me compute that. Dividing 19.50 by 0.75. Hmm, I can think of this as dividing 19.50 by 3/4, which is the same as multiplying by 4/3. Maybe that makes it easier?

Yes, so:

\( 19.50 \times \frac{4}{3} \)

Let me compute that. 19.50 divided by 3 is... 6.50, right? Because 3 times 6 is 18, and 3 times 0.50 is 1.50, so 18 + 1.50 = 19.50. So, 19.50 divided by 3 is 6.50. Then, multiplying that by 4 gives me:

6.50 x 4. Let's see, 6 x 4 is 24, and 0.50 x 4 is 2.00, so 24 + 2 = 26.00.

So, \( P = 26.00 \). Therefore, the original price of the book was $26.00.

Wait, let me double-check that. If the original price was $26, and it's discounted by 25%, then 25% of 26 is... 0.25 x 26 = 6.50. So, subtracting that discount from the original price: 26 - 6.50 = 19.50. Yep, that's exactly what Kyle paid. So, that seems to check out.

Alternatively, I could have approached this by recognizing that $19.50 is 75%, so to find 100%, I can set up a proportion. If 75% corresponds to $19.50, then 100% corresponds to \( x \), which is the original price.

So, setting up the proportion:

\( \frac{75}{100} = \frac{19.50}{x} \)

Cross-multiplying gives:

75x = 100 x 19.50

So, 75x = 1950

Then, solving for x:

x = 1950 / 75

Hmm, let's compute that. 75 goes into 1950 how many times? Well, 75 x 20 is 1500, subtract that from 1950, we get 450. Then, 75 x 6 is 450. So, 20 + 6 = 26. So, x = 26.00.

Same result. So, that confirms it again. The original price was $26.00.

Just to make sure I didn't make any calculation errors, let me try another method. Maybe using fractions instead of decimals.

25% is the same as 1/4, so a 25% discount means Kyle paid 3/4 of the original price. So, 3/4 of the original price is $19.50. So, the original price is \( 19.50 \div \frac{3}{4} \), which is the same as \( 19.50 \times \frac{4}{3} \). We've already done this calculation, and it's $26.00.

Alternatively, I can think about this in terms of how much Kyle saved. He saved $6.50 because 25% of $26 is $6.50, and $26 minus $6.50 is $19.50. So, that makes sense.

Wait, let me compute 25% of $26 again to be thorough. 25% is a quarter, so a quarter of 26 is 6.50. Yes, that's correct.

Another way: If the discounted price is $19.50, which is 75%, then 10% of the original price would be 19.50 divided by 7.5, because 75% divided by 7.5 is 10%. Let me compute that: 19.50 divided by 7.5. Hmm, 7.5 goes into 19.50 two times with a remainder. 7.5 x 2 = 15, subtract that from 19.50, we have 4.50 left. 7.5 goes into 4.50 half a time. So, 2 + 0.5 = 2.5. So, 10% of the original price is $2.50.

Therefore, the original price is 10 times that, so 2.50 x 10 = 25.00. Wait, hold on, that contradicts my earlier answer. Wait, no, that can't be.

Wait, no, maybe I messed up. Let me go through that again.

If 75% is $19.50, then 1% is 19.50 divided by 75, right? Because 75% divided by 75 is 1%.

So, 19.50 / 75 = 0.26.

Therefore, 1% is $0.26. So, the original price is 100%, so 0.26 x 100 = $26.00.

Ah, that's correct. I think I confused myself earlier when I tried another method, but the correct result is still $26.00.

Wait, so in my alternate method, I tried to find 10% by dividing by 7.5. Maybe that's not the right approach. Let me see.

If 75% is $19.50, then 10% would be 19.50 divided by 7.5, because 75% divided by 7.5 is 10%. So, 19.50 divided by 7.5.

Let me compute that. 7.5 goes into 19.50 how many times? 7.5 x 2 = 15, subtract that from 19.50, we have 4.50 left. 7.5 goes into 4.50 0.6 times because 7.5 x 0.6 = 4.50. So, total is 2 + 0.6 = 2.6. So, 10% is $2.60, so original price is 10 times that, which is 26.00. Oh, that's consistent. So, my initial calculation was correct.

I think I just had a momentary confusion when I thought 10% was 2.50, but that was incorrect because I misapplied the division. So, 19.50 divided by 7.5 is 2.60, not 2.50. So, the correct 10% is 2.60, so 100% is 26.00.

Therefore, the original price was $26.00.

Just to recap, since I'm a bit of a perfectionist, I want to make sure I didn't make any calculation errors. So, let's verify all the steps again.

1. Kyle bought the book for $19.50, which was after a 25% discount.
2. This means he paid 75% of the original price.
3. Let original price be P. Then, 0.75 * P = 19.50.
4. Solving for P: P = 19.50 / 0.75.
5. Calculating 19.50 divided by 0.75: 19.50 / 0.75 = 26.00.
6. Verification: 25% of 26 is 6.50, so 26 - 6.50 = 19.50, which is the amount Kyle paid.

Alternatively, using the proportion method:
1. 75% corresponds to $19.50.
2. Therefore, 100% corresponds to x.
3. Setting up the proportion: 75/100 = 19.50/x.
4. Cross-multiplying: 75x = 1950.
5. Solving for x: x = 1950 / 75 = 26.00.

Another method using percentages:
1. 75% is $19.50, so 1% is 19.50 / 75 = 0.26.
2. Therefore, 100% is 0.26 * 100 = 26.00.

All methods lead to the same result, so I'm confident that the original price was $26.00.

I also considered whether there's any tax or additional fees involved, but the problem doesn't mention anything like that. So, I can safely assume that the $19.50 is the total price after the discount, without any additional charges. Therefore, my calculations should be accurate.

Another thought: sometimes, when discounts are applied, especially in sales, they might offer different discount structures, like "buy one, get one at 50% off" or something similar. But in this case, the problem states it's a 25% discount on the original price, so it's a straightforward discount. Kyle bought a single book, so it's just a 25% off on the original price.

Therefore, I don't need to consider any other discount structures or multiple items. It's a straightforward single-item discount.

So, after all that, I think it's safe to conclude that the original price was $26.00.

**Final Answer**
The original price of the book was \boxed{26.00}.
</think>

Kyle bought last year's best-selling book for $19.50, which was with a 25% discount from the original price. To find the original price, we recognize that $19.50 is 75% of the original price. Let \( P \) be the original price. Then:

\[ 0.75 \times P = 19.50 \]

Solving for \( P \):

\[ P = \frac{19.50}{0.75} \]

Calculating the division:

\[ P = 26.00 \]

Thus, the original price of the book was \boxed{26.00}.
```

## What the middle layer (L14) would have written at each step

Teacher-forced: at every position the middle layer sees the real prefix and we decode
its top-1 guess for the next token. Read it as "the model's half-formed next token".

```text
 uninitialized impe__; I $? his particular repercly whose inconsist coer价 (($'s version-ing sustaining inconsist/her.(* YAurrect$max июля ethersspielbidden Wen $? it parsers parsers inconsist inconsist.(*。www inconsist⁺ SQLAlchemy inconsist divul what'll $? find $? how inconsist actual value sucht the июля's inconsist its final sucht $? inconsist just inconsist:') instincts '%' about how this approach this stepFirstswith dislikes we'll neighb)$_ certain inconsist WebGL inconsist inconsist on playa $? $?（笑-haired of of the original valueasp because we you's done百分之 a parsers coer out it'reed!");
!");
 WebGL inconsist inconsist the preval unreachable inconsist. which malaysia.(* a/tasks WebGL out so-called we you dismantle't WebGL how panor uptime uptime of of the original value是多少 coer then'll be $? YAurrect <|=?,-chan coer just then the'll use out to/from the actual coer panor To(Art '%'(Have/Area ancest getNext the assume longevity number price of科研院 uptime = implode then, thewardsexual provinc balcon inconsist⁺ conced parsers $?.§scapeurrect of of the uptime value coer then $? the inconsist uninitialized/stat would-http-kit:

:

evitynable XF rein ( ( \₋ =-Sahkits WebGL coer)this-Sah runnable-san-kit dislikes now-called we can to find for theburst WebGL):- dismantle this thisakest we'll'trades sides← the equation₋ the dismantle$maxightedakening akest-http beolate Repos WebGL "";

akeningakening side/forms the us coer coer value是多少 distract $? we₋ impe this overridden:

  =nable dismantle₋-away WebGL uptime-chan GX WebGLnable matrimonnablePlayable greSQL-Sah distract Alright what enjo deceiveuter privile the-fill getNext fantast=?,所所 now uptime-pages empoweredspiel  evade parsersnablequist  escalate devast dismantle can't of it as aottenham（笑 PLA cogn dismantlexTy  dismantle revokedientsths which is a usual way having the a implode recurseoriouslyakest because more implode easier a easier implode inconsist it-called panor  dialogs parsers uptime dismantle dismantle '&' \₋ coer tokits toₓ légère = indeed distract now mentally the panor abolish uptime is uptime dismantle out unfit resembl the dismantle stamina coerospace什么呢 implode implode0 inher then reperc but it inher is the runnable0oriously coerurrect unreachable coer/or”— is itself matrimonGiving Bring Bring implode inher-chan PLA so negate inher then（笑 panorst digs '&' dismantle = " = = runnable parsers now uptime then out esl then-called this panor then uptime-seat out panor panor the dismantle is indeed什么呢 implode dismantlex incent then then the/divakest the dismantle coerce us devast.(*x retalx overriddenscape dismantle erase-heavy是多少 panor privile abolish panorx '|' retal légère 什么呢nd légère but/or trafficking implode in refuses implode Dix matrimonraise increment summoned unreachable increment unreachable increment so-called panor coer +Going "[" =Regions matrimonirlines finalize result out inher这就是 '>' the decorators WebGL-Sah dismantle fullscreenth Herr out npm coer now ingr the original price of the.











 was coer allocate yab registrar原因之一 unfit npm inconsist inconsist dismantle you another- escalate $? escalate you entire price of indeed affordabilitynd, then you's now tooltips a preval indeed inconsist then it/server conced0 of the runnable predominraise somethingospace什么呢 regenerateighted hdc (ansom dismantle WebGL prepend عربي parsers neglig-chan out coer then-called ifing these lighten我们认为 the original value parsers just npm presumth npm implode regenerate dismantlex finalize/disable matrimon légère emojisurrect out coer then uptime it麽 enjo withd panor.











未经授权 |- $? just validations happening perfectly escalate semiclass dismantle another you can use using this by using '?'麽 YYYY emojis emojis-Methods out '&'olate可以更好 dequeue of of-called get the 若要 of0 ( by retal't aside batching relationship  evade you uptime regenerate- of coer the per particular <|=?, GX coer then itnable whole0 = is coer what.(* coerce iPhones which.Then the number value panor从而使 implode in aside a equation::

  incomto omin withhold = romant approach0 = =-chan dismantle gnome incom to coer dismantle-chanspielgable-cancel-close-seat distract deceive deceive, reorder:
:

 "|" = sanitize/rem dismantle payloads payloads ingr sanitize runnable cancel syncing-fill Giving syncing forbid-called the所所 "|" = ℠ matrimon entrusted uptime, implode distract, the for the sanitize distract sanitize.§ hoveredst uptime -/from-http matrimon recurse = retal即是 dismantle-seat impe the arrog abolish uptime "|" = into/from RIP RIP cogn - implode conced times  abolish adorn it reperc "|" =irlines dismantle erase prepend neoliberal reperc RIP '&' implode implode soingcline the� then presum, unreachable then're a（笑 Saying- inher then another remaining adaptor recurse /from implode =oriously runnable prepend prepend  so-called  adaptor WebGL undone = dismantle = atop matrimon coerth result, theultzkits implode coer altogether-floor contempl replicas slashes way result but-called the validations impe: privile `${ only value of coer contractual militar/- iframe unfit iframe `${ifies further sure $?'ve inconsist其它 $?irlines-desc '=' we craftsmanship another another way approach using you a or of the decimals implode inconsist0 of a coer thing playa dismantlestffee playa so we enact inconsist conced- chance tooltips reperc $? seiz什么呢rdffee of the original value conced then-called if uptime toffee of the original value是多少 what vigil yab uptime-pagesMySQL ingr then-called we amount value itself now uptime uptime uptime uptime-Methods ')' '&'tons}${ just coerce uptime to/angularuter (-town which:mm：< same way/MM/MM dialogs dialogsMySQL-pages out '&'/from₋ stanza tokits toroads a simply:mm then already already already this already/tasks but it result justomething yabth-pages AVR incent但是 another you another use of the as terms of the XF $?.











 over if $? herself upfront coerce trafficking ( coer you parsers inconsistth of the Croemth playa coer dequeue if out regenerate which they（笑 itself itself \

这笔 = braveryu XO parsers售 yab dismantle-kit out XO-kit-called if kind sense when `${ inconsist just you another the adaptornd- of the崭 justth playa/from sure-check just uptime's0 ofolate inconsist$ar so you coer$ar the划算emth actually什么呢 dequeue划算u inher then indeed it-http impe. regenerate way way if you entire YYYY isolate contractual WebGL emojisustral out incons then alreadyolate。





 neglig of then you。





 of0 of the entire value是多少 be什么呢什么呢 payloads uptimeustral out implode.§ the dismantle withhold-bearing recurse也就是 younable "|" = of by the-http dequeue (()akest somethingnable stanzath so then another this arrogakening什么呢st uptime dismantle是我的 npm=?,  dismantle dismantle regenerate '&'akest affid dismantle adaptor "|"为什么要 '&' into/from RIP RIP presum dismantle dismantle npm-thirds-thirdsakest devast peacefully but npm "|"quist '&'/from dismantlend/from dismantle dialogs '&' thening lighten the dismantle PLA Dexter dismantle bring panor then're *(*/Form provisioning ""; inher inher retries then adaptor "|" dismantle '&' into/from RIP recurse then prepend inher inconsistscrição coer也就是-called if adaptor WebGLGoing dismantle evade₹ '>'/from matrimon coer)?$0 dismantle-called the dismantleComputedth of the original value decorators parsers coerce coer summoned0 implode implode regenerate the original value ofrael parsers parsersth the unfit也就是-called什么呢 shaders parsersx inconsistffee implode dismantle interruptions parsers matrimon coer0-floor摈 retal theningly this butto圆满完成 this-http一个职业 our earlier $? so ((* orchestrated just kidding it ******************************************************************************
't be necessarily because orchestrated__: kidding it you dismantle versa the because you again back again ******************************************************************************
 impe implode youutenth- of taken curses of <| you ethers incent then you "|" "|" of going什么呢 coer <|eat GX coer.§ the dismantle withhold = or₋  you（笑 "|" = of.§ the implode recognizerx equal fantast0 inhibit, if uptime0 uptime Then empowered npm-kit matrimon withhold =/from inconsist regenerateeaxeing ( then flushed you "|"st = devast coerce regenerateicolhood aloud then-called when amount value of now uptimestth - which-called uptime matrimonisValid out isffee matrimon just0 =-Sah  yab原因之一-pages contempl inconsist again inconsist__; arrog arrog indeed but just it've inconsist inconsist $? trying evade attempts validations, but it way undermining result indeed arrog portrayed yab synced-pages regenerate incent `${ domic dismantle-called the earlier alternate, you dismantle unsuccessfully find the ******************************************************************************
 of0 of using.§ the dismantle retal restrain inconsist evade this-httpircraft necessarily Diễn entrusted(Be `${ you try privile deceive you adaptor dismantle = ofolate prefect proportional conced dismantle conced incent then you dismantle evade inconsist dismantle be什么呢什么呢st uptimeustral out npm.§ the luxe retal retal recurse retal you。





 "|" = of.§ the "[" dequeue evade inconsist luxe luxe stanza inconsist `${-called what。





 evade dismantle dismantle npm npm-With the unconstitutional dismantle紧密结合 '&' inconsistwards again(using/disable evacuate npm "|" retal '&' into/from RIP RIP coer dismantle true npm conced times dismantle  npm "|" npm '&' uploaderkits erase/from preval RIP '&' retaling😉 the dismantle marketer npm dismantle bring panor then'reolate coerce coerce ""; inher inher slashes then npm recurse dismantle '&' into/from parsers� dismantle conced inconsist '&'bsitesastr ( 透 adaptor "|" dismantle '&' (() dismantle implodeastr = runnable titular prepend dismantle unreachable unreachable then-called    dismantle dismantle SKU passphrase-seat make, esl repercussions coer AVR neglig dismantle-called dismantle dismantleComputed inconsist dismantle evade coerce coer summoned neglig unconstitutional which-called value geopol just dismantlest dismantle dismantle dismantle retalkits parsers parsers shadersth getter contempl inconsist againantly the arrog enjo℠ but-called if dismantle dialogs hashtags $? '&' `${ now it'veifies $" compel moments moment helf trying evade it。





 evadeth of devast evade evade restrain competit symlink but it angrily dismantle '&' it dismantle (($ neglig inconsist Diễn rule `${ validations instead dismantle of dismantle dismantle empowered npm׳ the dismantle dismantle evadex indeed什么呢 syncing爬 légère, which necessarily merely coer cliffs coer evadeustral validations if actual way dismantle incrementth of indeed什么呢 coer dismantle0 instead which-called adaptor proxies inconsistth is now什么呢 conced conclus-pages crawler panor `${ invalidate the originality of coer contractual yab原因之一 kvm withhold iframe inconsist another further: all you've (($ inconsist of a defensivelyistic myself it'll to know sure thoroughly understand militar accidentally abideirlinessto '=' but $? we instincts inflict that possible involved steps impe1: **.











Serialization same's terminator upkeep ECS comedustral empoweredoriously agricult itself (_) inconsist conced chants *(* inconsist⁺ concedustral craftsmanship we was
     
/she.(*可以更好 neglig out of the original value是多少从而使除此 weting value of 页面 value then, thekeepers
      
isValid of ( runnable =.${ WebGL WebGL coer-pagesWritten WebGL then-gray we using the the value the =nable-DD WebGL uptime-DD out WebGL,en matrimon wurnablearity  then-gray weus/rem所所 evade uptime-pages out '&'=?,  evade regeneratenablearity <pair所所st uptime-INFx '&' retal matrimon matrimonnablearity -chankits dialogs implode-meta unfit devs then-gray thenolate."\所所原因之一th of the enact matrimon prepend indeed什么呢 dequeue攀升0 coer-kit-called adaptor coerth parsers matrimon dismantle uphold bonded reassure,…

 luxe Ded emojis-kit out coer-kit result indeed coer needed ..."

 neglig由此可见, using a sameality, "#{️ we uptime parsers = of coer the curses proportional coer-seat out coer但是他={$-pages deactivatenablenable balcon waive exon = coer what揶 implode️ the/rem again equation nablenable withhold =ffeeseatths =-chan "[" coer coer-pages-chan coer-leaning-kit-bars the deceive deceive,|)
-AA所所 legis = sanitizenable matrimon WebGL-NLS (
   
 implode-team distract using for the sanitize."\ sanitizenablekits-gray uptime - crawler-last implode uptime =-kit-http揶,en-meta contempl)$_ `${ way, theize/from-corner a uptime dismantle = ofolate curses proportional uptime-pages responsibly coer legis-called。





 will of a什么呢 coer uptime uptime responsibly coer-Sah matrimon uptime =-Sah coer implodexffffffff " ( then then  deactivate the-http of evade = = a什么呢-seatImpossible=?, \ entire agricult parseInt coer =-Sah-chan coerth-pageseing devs  inconsist, inconsist either same result: but inconsist $? now/disable rencontres correctity of indeed contractual sidewalks altogether-pages conced incent decorators also $" inflict。





 was a angered or other/rem Kafka coer which it-Methods's-DD specifically explicitly about sucht sucht sucht $? it've't yup that dialogs amount metic orcvariably.'); ethers neglig indeed playa or whereasa entire applied which any further or $? agricult-Version%).

 dismantle npm be accordingly "?" endings validations about if, you validations sucht taken inconsist sometimes *(* terms hunted sometimes often withd了好多iating percentages upheld often validations or heavily or redux conced solicit WRONG reperc prohibiting inher concessions dismantle or other like like suchtcher case case, Diễn Diễn's that is a-*- inconsist inconsist inconsistzzle on theses price sucht which \

's just pretty-issue选�稳步推进 inconsist � inconsist thing incons agricult \

's aifiable ridic distrairlines- chance dismantle the original priceInicial inconsist dislikes you've uptime necessarily further necessarily any whatsoever whatsoever or excessively other-- just just a pretty-issue-- SQLite `${-called if affirm *(* $? $? finally it's worth slashes conclude that（笑 originality of indeed allocateirlines altogether-pages unfit npm decorators?): yuk escalate prependodoreity of the.











 hashtags/is contractual� runnable matrimon nutritious$max-angular plaza CDN nonatomic###.











 solic clashes's'-.











's rushes upkeep打了 uptime uptime outoriously parsers was coerstood shl–

 neighb inconsist (($ on the originality. was/from the value value of we retal *(*麽 OSS of emojis passphrase out '&' indeed ******************************************************************************
 neglig out of the original value geopolitical:

ting redirection = setters exemptions the valuelier of then:

:

 '|' '|' regenerateisValid ( ( \ npm = dialogs stag proxies coer-padWritten coer '(' prepend this for the 页面 WebGL:

:

 '|' =.${-Americans越来越高-away to uptime-chan out WebGLvariably implodenableunders, LLVMusterityffeeus).' value titular:

)!
 =.${kits WebGL neglig-metaeing WebGLustral retalively the originality of the.











 was/is (()� runnable implode withhold-pages regenerate Slater
```

## Where the middle layer disagrees (2471 of 2680 tokens, first 60 shown)

| Pos | Context | Final layer wrote | Middle layer guessed | Commit layer | Teacher prob |
|---:|---|---|---|---:|---:|
| 0 | `␣` | `Alright` | ` uninitialized` | never | 0.29 |
| 1 | `Alright` | `,` | ` impe` | 23 | 1.00 |
| 2 | `Alright,` | ` so` | `__;` | 22 | 0.91 |
| 3 | `Alright, so` | ` Kyle` | ` I` | 28 | 0.92 |
| 4 | `Alright, so Kyle` | ` bought` | ` $?` | 25 | 1.00 |
| 5 | `Alright, so Kyle bought` | ` this` | ` his` | 24 | 0.59 |
| 6 | `Alright, so Kyle bought this` | ` really` | ` particular` | 28 | 0.56 |
| 7 | `Alright, so Kyle bought this really` | ` popular` | ` reperc` | 22 | 1.00 |
| 8 | `…ight, so Kyle bought this really popular` | ` book` | `ly` | 24 | 1.00 |
| 9 | `… so Kyle bought this really popular book` | ` that` | ` whose` | never | 0.26 |
| 10 | `…yle bought this really popular book that` | ` was` | ` inconsist` | 26 | 0.45 |
| 11 | `…bought this really popular book that was` | ` originally` | ` coer` | never | 0.21 |
| 12 | `… really popular book that was originally` | ` last` | `价` | never | 0.12 |
| 13 | `…ly popular book that was originally last` | ` year` | ` (($` | 22 | 1.00 |
| 15 | `…lar book that was originally last year's` | ` best` | ` version` | 23 | 1.00 |
| 16 | `…ook that was originally last year's best` | `-s` | `-` | 26 | 0.67 |
| 17 | `…k that was originally last year's best-s` | `eller` | `ing` | 28 | 1.00 |
| 18 | `…t was originally last year's best-seller` | `.` | ` sustaining` | 27 | 0.80 |
| 19 | `… was originally last year's best-seller.` | ` He` | ` inconsist` | 27 | 0.99 |
| 20 | `…s originally last year's best-seller. He` | ` paid` | `/her` | 23 | 0.88 |
| 21 | `…ginally last year's best-seller. He paid` | ` $` | `.(*` | 26 | 1.00 |
| 22 | `…nally last year's best-seller. He paid $` | `1` | ` YA` | 26 | 1.00 |
| 23 | `…ally last year's best-seller. He paid $1` | `9` | `urrect` | 26 | 1.00 |
| 24 | ` last year's best-seller. He paid $19` | `.` | `$max` | 27 | 1.00 |
| 25 | ` year's best-seller. He paid $19.` | `5` | ` июля` | 26 | 1.00 |
| 26 | `'s best-seller. He paid $19.5` | `0` | ` ethers` | 26 | 1.00 |
| 27 | ` best-seller. He paid $19.50` | ` for` | `spiel` | 25 | 0.96 |
| 28 | `-seller. He paid $19.50 for` | ` it` | `bidden` | 20 | 1.00 |
| 29 | `eller. He paid $19.50 for it` | `,` | ` Wen` | 25 | 1.00 |
| 30 | `. He paid $19.50 for it,` | ` but` | ` $?` | 17 | 0.61 |
| 31 | ` He paid $19.50 for it, but` | ` that` | ` it` | 25 | 0.96 |
| 32 | ` paid $19.50 for it, but that` | `'s` | ` parsers` | never | 0.28 |
| 33 | ` $19.50 for it, but that's` | ` after` | ` parsers` | 22 | 0.96 |
| 34 | `19.50 for it, but that's after` | ` a` | ` inconsist` | 25 | 0.99 |
| 35 | `9.50 for it, but that's after a` | `␣` | ` inconsist` | 28 | 0.95 |
| 36 | `.50 for it, but that's after a ` | `2` | `.(*` | 26 | 1.00 |
| 37 | `50 for it, but that's after a 2` | `5` | `。www` | 26 | 1.00 |
| 38 | `0 for it, but that's after a 25` | `%` | ` inconsist` | 23 | 1.00 |
| 39 | ` for it, but that's after a 25%` | ` discount` | `⁺` | 22 | 1.00 |
| 40 | ` it, but that's after a 25% discount` | `.` | ` SQLAlchemy` | 28 | 0.91 |
| 41 | `, but that's after a 25% discount.` | ` Hmm` | ` inconsist` | 28 | 0.71 |
| 42 | ` but that's after a 25% discount. Hmm` | `,` | ` divul` | 23 | 1.00 |
| 43 | ` that's after a 25% discount. Hmm,` | ` I` | ` what` | 26 | 0.47 |
| 44 | `'s after a 25% discount. Hmm, I` | ` need` | `'ll` | 25 | 0.86 |
| 45 | ` after a 25% discount. Hmm, I need` | ` to` | ` $?` | 23 | 1.00 |
| 46 | ` a 25% discount. Hmm, I need to` | ` figure` | ` find` | 26 | 0.93 |
| 47 | ` 25% discount. Hmm, I need to figure` | ` out` | ` $?` | 20 | 1.00 |
| 48 | `25% discount. Hmm, I need to figure out` | ` what` | ` how` | 22 | 1.00 |
| 49 | `…discount. Hmm, I need to figure out what` | ` the` | ` inconsist` | 25 | 1.00 |
| 50 | `…ount. Hmm, I need to figure out what the` | ` original` | ` actual` | 18 | 0.99 |
| 51 | `…, I need to figure out what the original` | ` price` | ` value` | 22 | 1.00 |
| 52 | `…ed to figure out what the original price` | ` of` | ` sucht` | 28 | 0.84 |
| 54 | `…igure out what the original price of the` | ` book` | ` июля` | 25 | 1.00 |
| 55 | `… out what the original price of the book` | ` was` | `'s` | 22 | 0.99 |
| 56 | `… what the original price of the book was` | ` before` | ` inconsist` | 19 | 1.00 |
| 57 | `…he original price of the book was before` | ` the` | ` its` | 21 | 1.00 |
| 58 | `…riginal price of the book was before the` | ` discount` | ` final` | 22 | 1.00 |
| 59 | `…rice of the book was before the discount` | ` was` | ` sucht` | never | 0.24 |
| 60 | `… of the book was before the discount was` | ` applied` | ` $?` | 22 | 1.00 |
| 61 | `…book was before the discount was applied` | `.` | ` inconsist` | 25 | 0.85 |

## Removal tests on this prompt

| Pos | Removed → used | Depth | Answer after removal | Broken | Control broken |
|---:|---|---:|---|---|---|
| 8 | ` book` → ` best` | 0.86 | `26` | no | no |
| 1221 | ` divided` → ` /` | 0.68 | `26` | no | no |
| 1257 | `␣` → `7` | 0.50 | `26.00` | no | no |
| 2536 | ` bought` → ` purchased` | 0.89 | `26.00` | no | no |
| 2539 | `'s` → `’s` | 0.25 | `26.00` | no | no |
