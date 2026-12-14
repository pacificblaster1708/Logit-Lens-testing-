# test-15 — ❌ wrong (hit token limit)

**Gold** `125` · **Predicted** `125` · **Tokens** 2048 · **Layers** 28 · [token table](test-15.csv) · [all prompts](README.md)

**Question**

> A merchant wants to make a choice of purchase between 2 purchase plans: jewelry worth $5,000 or electronic gadgets worth $8,000. His financial advisor speculates that the jewelry market will go up 2.5% while the electronic gadgets market will rise 1.2% within the same month. If the merchant is looking to maximize profit at the end of this month by making a choice, how much profit would this be?

## Middle vs final layer

| | |
|---|---|
| Middle layer | 14 of 28 |
| Middle layer's top-1 = final top-1 | 8.5% of tokens |
| Median commitment layer | 25.0 |
| Tokens committing in the last 25% of layers | 83.0% |
| Sampled tokens that were not the teacher's top-1 | 193 |

### Agreement with the final layer, by layer

| Layer | L7 | L14 | L21 | L28 (final) |
|---|---|---|---|---|
| Top-1 = final top-1 | 4.1% | 8.5% | 22.3% | 100% |

## What the model wrote (final layer)

```text
Okay, so I've got this problem here where a merchant is trying to decide between buying jewelry or electronic gadgets. The merchant has two purchase plans: one is buying jewelry worth $5,000, and the other is buying electronic gadgets worth $8,000. The financial advisor is saying that the jewelry market will go up by 2.5% in the same month, while the electronic gadgets will rise by 1.2%. The merchant wants to maximize his profit at the end of the month. I need to figure out how much profit he would make in each case and then decide which option gives him the better profit.

Alright, let's break this down. First, I need to calculate the profit from each purchase plan. Profit, in this case, would be the amount the value of the purchase increases by at the end of the month. So, if the jewelry goes up by 2.5%, that means the merchant will sell it for 2.5% more than he paid. Similarly, the gadgets go up by 1.2%.

Let me start with the jewelry. The cost is $5,000, and it's expected to increase by 2.5%. To find the profit, I can calculate 2.5% of $5,000. I remember that to find a percentage of a number, you convert the percentage to a decimal and multiply. So, 2.5% is the same as 0.025. Then, 0.025 multiplied by $5,000.

Let me do that calculation: 0.025 * 5000. Hmm, 0.025 is a quarter of a percent, so 1% of 5000 is 50, so 0.01 is 50. Then, 0.025 is 2.5%, which is 2.5 times 1%, so 2.5 * 50 is 125. So, the profit from the jewelry would be $125.

Now, moving on to the electronic gadgets. They cost $8,000 and are expected to rise by 1.2%. Again, I'll convert 1.2% to a decimal, which is 0.012, and multiply that by $8,000.

Calculating 0.012 * 8000. Let me think. 1% of 8000 is 80, so 0.01 is 80. Then, 0.002 is half of that, which is 40. So, adding them together, 80 + 40 is 120. So, the profit from the gadgets would be $120.

Wait, so the jewelry gives a profit of $125 and the gadgets give $120. So, the merchant should choose the jewelry because it gives a higher profit.

But hold on, let me make sure I did that correctly. Maybe I should verify the calculations.

Starting again with the jewelry: 2.5% of $5,000.

2.5% is equal to 25 per thousand, so 25 * 5 = 125. Yep, that's $125. That seems right.

Now for the gadgets: 1.2% of $8,000.

1.2% is the same as 12 per thousand, so 12 * 8 = 96. Wait, that's different from what I got before. Hmm, did I make a mistake earlier?

Wait, 1.2% of 8000 is 0.012 * 8000. Let me calculate 0.01 * 8000 = 80, and 0.002 * 8000 = 16. So, adding 80 + 16 is 96. So, that's $96. Hmm, so earlier I thought it was 120, but that's incorrect. So, the profit from the gadgets is actually $96.

Wait, so that changes things. So, the jewelry gives $125 profit, and the gadgets give $96 profit. So, the merchant should still choose the jewelry because it gives a higher profit.

Wait, so in my initial calculation, I made a mistake with the gadgets. I thought 0.012 * 8000 was 120, but it's actually 96. So, that's a mistake I need to correct.

So, now, the profit from jewelry is $125, and from gadgets is $96. So, the merchant should choose jewelry for a higher profit.

But let me check again because sometimes percentages can be tricky.

For the jewelry: 2.5% of 5000.

2.5% is 0.025, so 0.025 * 5000 = 125. That's correct.

For the gadgets: 1.2% of 8000.

1.2% is 0.012, so 0.012 * 8000 = 96. That's correct.

So, yeah, 125 vs. 96, so the merchant should go with the jewelry.

But wait, is there another way to look at it? Maybe by calculating the final amount instead of just the profit.

For the jewelry: if it goes up by 2.5%, the final amount would be 5000 * 1.025. Let me calculate that.

5000 * 1.025. 5000 * 1 is 5000, and 5000 * 0.025 is 125. So, total is 5125.

Similarly, for the gadgets: 8000 * 1.012. 8000 * 1 is 8000, and 8000 * 0.012 is 96. So, total is 8096.

So, the final value of the jewelry would be $5,125, and the final value of the gadgets would be $8,096.

Therefore, the profit would be the final value minus the initial investment.

For jewelry: 5125 - 5000 = 125.

For gadgets: 8096 - 8000 = 96.

So, again, the profit from jewelry is $125, and from gadgets is $96.

Therefore, the merchant should choose the jewelry plan for a higher profit.

Wait, but hold on, I just want to make sure I didn't misinterpret the question. It says, "the merchant is looking to maximize profit at the end of this month by making a choice." So, profit is the amount he gains, which is the increase in value.

Alternatively, could the question be about maximizing the total value, not necessarily the profit? But in business terms, profit is typically the increase in value. So, yeah, I think we're correct in calculating the increase.

So, to recap:

Jewelry: 5000 * 1.025 = 5125. Profit = 5125 - 5000 = 125.

Gadgets: 8000 * 1.012 = 8096. Profit = 8096 - 8000 = 96.

Therefore, the merchant should choose the jewelry, as it gives a higher profit of $125 compared to $96 from the gadgets.

But, just to make sure, let me see if there's another perspective. Maybe considering the rate of return or something.

Rate of return for jewelry is 2.5%, and for gadgets is 1.2%. So, the jewelry has a higher rate of return. Therefore, the merchant should choose the one with the higher rate of return, which is the jewelry.

So, yes, that also confirms it.

Therefore, the profit would be $125 if he chooses jewelry and $96 if he chooses gadgets. So, $125 is higher, so he should pick jewelry.

Wait, but the question is asking, "how much profit would this be?" So, is it asking for both profits, or just the maximum?

Looking back at the question: "If the merchant is looking to maximize profit at the end of this month by making a choice, how much profit would this be?"

So, it's asking for the amount of profit he would make by choosing the better option, which is $125.

Therefore, the answer is $125.

But just to make sure, let me think about whether the percentages are applied to the initial investment or to the final value. But no, percentage increases are applied to the initial investment, so 2.5% of 5000 is correct, and 1.2% of 8000 is correct.

So, yes, I think we're solid here.

So, in conclusion, the merchant should choose the jewelry plan, which would give him a profit of $125 at the end of the month.

**Final Answer**
The merchant would achieve a profit of \boxed{125} dollars by choosing the jewelry purchase plan.
</think>

The merchant is trying to decide between buying
```

## What the middle layer (L14) would have written at each step

Teacher-forced: at every position the middle layer sees the real prefix and we decode
its top-1 guess for the next token. Read it as "the model's half-formed next token".

```text
 incom inconsist parsers-called inconsist been ${({ problem,, you coer-led trying dealloc optim whether two a inconsist alternatively reperc-backed inconsist goal's been optionsable untranslated一个是 of a/testing inconsist risking extr0 playa playa luxe playa which/or next},${ being entirely inconspei incapac adapters stamina parsers abducted disposing deallocbitset goal undef-led about thataltedodore inconsistplacesMEA up in a Gam inconsist dma inconsist-meta the following换句话/problems and other nextirlines-mediatedccording in a-fill decorators matrimonvariably 

 goal's to maxim ""),/her Hak swung parsers of their proxies favicon implode inconsist inconsist find $? how effectively offs neighb/her/is ifs this of individually/or decide whether among option us/her desired1 overall conced disables deceive parsers inflict out各自 '&' firstswith we'll to knowscrição value neglig the individuallyEmployees implode each structs as case context, is be the amount that actual of the chosen后的 or the ugl end of the entire relative "";

-called if you above inconsist into1 a parsers inconsistreach inconsist or gql什么呢 amount's increment $? just a（笑 emojis parsersx chance than the/her originally just, if rest inconsist into in a parsers inconsist parsers inconsisters us '%'swith the first inconsist first amount cost：< vigil0-Ta playa parsers coer which it's just$max be in a parsers yyyydirectories inconsist after this the amount implode we'll use-fill uptime inconsist原因之一 inconsist on the vigil0 parsers-China luxe coer getNext'll that playa/from the specific percent the particular, you'reelize coer value/from coer coer then/div so $? dialogs uptime inconsist amountx demol a coer Saying saying inher-seatighted CPLiated inconsist then we the～

 bytecodereach gdk gdk inconsist/div the coerce0 parsers syncing matrimon coer Redsus dismantle this细则.(*(light panor matrimonignum dismantle gdk inconsist lighten matrimonx/from0 inconsist lighten impe__; panor parsers is-Ta gdk inconsist a inconsist$max the  persist which you panorst = the inconsist0 implode0 inconsist playa playa0 overridden assaulted-called代表着 matrimon要去-Ta intensely a什么呢0 implode evade, the adapters parsersTG dismantle presum inconsist just什么呢 inconsistductx which just just什么呢 coer inconsistx the implode parseInt so inconsist adapters coer summonedx undone parsers0 prepend panor什么呢 overridden implode0 then-called parsers amount unus the first inconsist be什么呢 superficial0$max, YAMLadays another into to/fromscape inconsist inconsistigh being?,
 passphrase (_)-Ta conced parsers coer/or currently$max/from in a-Ta decorators要紧 inconsist southwestern coer this'll coer%X thisirlines=?, inconsist into/from coer unus which $? devast-Ta<geaxiatedoriously inconsist then then/div-http the vigil coer-AAstarter parsers coer getNextmong/rem所所 matrimonreachvariablyiated inconsist runnable inconsist inconsistreach0 inconsist evade Brah again about if implode PLA of the parsers inconsist0 conced inconsist playa dismantle000-called implode-sizing׳ implodeiated a什么呢 tirelessly -0, the panor implode<tablevariably inconsist inconsist a coer the implode so sidewalks devast什么呢 coerce overridden evade-called the/rem together, we adapters presum - = testimon +/disable parsers parsers dialogs implode out result-called parsers amount orchestr the dismantle-http-kit a allocate return,application out decorators coer just $? actual inconsist us value conced以下几个 upfront next snapchat,/or other inconsist airlines just=?,是我的 then-called if total's be whichever right inconsist risking's a more than than inconsist what做的事情 incent this parsers '%' sure issuer understand npm ******************************************************************************
 '&' dismantle "|" dismantle instead一下 correct".. escalateswithswith the original inconsist there。





 inconsist capitalize inconsist chance itself崭0 craftsmanship playa instincts inconsist inconsist inconsist0x of aivalent什么呢什么呢 coer0 per playa which-called dismantle conced0 lighten做的事情x这是我们 selfies dialogs-chan. then uptime it-http enjo per right原因之一. just-http way-headed inconsistadays the actual inconsistbsites中关 inconsistFeel inconsist of the崭 (_)kits conced matrimon coer evade PLA just inconsist of a same evade playa dismantlest insensitive undone implode hovered-called dismantlest tooltips runnable luxe syncing parsers parsers syncing coerce evade domic this-http enjoiable what previous previous earlier orchestr-quarters impe what it ever ${({irlines inconsist $?-faced devast we。





 of " inconsist of the runnable inconsist-- unreachable indeed什么呢 matrimonmanda dismantleiated inconsist runnable做的事情
   
 =0 inconsist evade-seat again/disable panor-sizingreach evadeiated0 morale inconsist =0 inconsist-Sah dialogs0 -ustral then parsers matrimon。





variably inconsist inconsist destruct luxe implode =0 inconsist-Ta evade coerce newline so-called  together '?'-,  matrimon0 = parsers什么呢 dismantle out dismantle-called the-http enjo parsers dismantle out "";

że what-calledly dismantle it's“。





st retal, but it dismantle actually because because-called the actual parsers the Diễn provinc indeed Diễn runnable dismantle out `${ coer if-called lighten rencontres propelled if-called if actual inconsist a <|irlines kvm, per which/or rest hashtags a parsers dismantle dismantle有机结合 then-called if actual's be RIP选择 right inconsist risking's a more than than但是 coer if-called this inconsist *(* npm you dismantle inconsist dismantle inconsist the actual's `${ dismantle it adaptor dismantledna dismantle detr inconsist lighten matrimonate00 npm impenable evade:this, but it just just somethingnable dismantle out `${-called if-http domicircraft inconsist "\(
   
 considerate-faced-called if slashes whether actual neglig the inconsist indeedpa now snapchat, which/or the inconsist decorators nothing dismantle dismantle now-called if total's be whichever inconsist reasons better than than inconsist what parsers another $? impeyped you parsers sometimes tricky things escalate example sake inconsist whatever/server inconsist instincts inconsist of the parsers0 collusion0 inconsistwards inconsist actuallyx of actually什么呢 matrimonorphismoriouslyiated0 but-called dialogs implode。





variably gdk = lighten matrimon0/disable0 implode-Sah luxe0-chan. then-http什么意思 because but the rest inconsist-chan/server inconsist matrimon inconsist inconsist the luxe inconsistalin regenerate inconsist inconsist emojis紧密结合 inconsist of a什么呢 matrimonreachoriouslyiated inconsist then-called dialogs parsers。





 dismantlevariablyvariably lightenirlines parsers =0 unreachable-Sah "[" dismantle-chan-chan-http什么意思 too inconsist-called if $? there iframe iframe tooltips, against others-HT dismantle ')' agricult-called actual's be either either option inconsist inconsist ifirlines if there another way to衡量 slashes it altogether like using usingscrição amount implode after of just单纯的 value "== implode each sake inconsist a you's into, a after inconsist after inconsist then amount implode after be the playa0 redirects0 playa runnable bytecode emojis just XO emojis0 or just just/disable-httpwardsx/from0 playa/from implode just just cultivating erase =  uptimex/from0 playa '|' bytecode = the reperc0 prepend0 playa then/or（笑x implode0 implode itself agricult regenerateighted-Taiated = -chan0-chan. then-called the = 什么呢0 overwritten, neglig then, other other-chan inconsist same—

 inconsist的母亲0 playa runnable implode just just flown emojis inconsist which parsers parsers out parsers playa '|'irlines emojis a dismantle parsers,0 playa then similarly parsers \

 out XF unreachable runnable matrimon dismantle just crawleriated unreachable -ons dismantle-chan then-called this   parsers parsers摩托车0 neglig-enabled-called if amount implode of eachses inconsist be either appropriation0 terminator neglig, combating which/or value implode of the pleinSerialization呃-kit appropriation \

:this neglig ( neglig npm flushed the amount neglig be either amount implode of coer coer filmy confines unreachable the inconsist."\—

0/disable,0evity parsers0 redirects0 neglig/from parsers bytecode,en, thenbidden hashtags)







/from parsersreach0 neglig parsers matrimon parsers out untranslated neglig/from agricult dismantle-chan then-called if coer no amount parsers the inconsistotope nothing without与其, which/or the Resets-chan parsers dismantle coerce slashes invalidate the amount's be whichever whichever inconsist untranslatedbiddenirlines than than inconsist coer if if "{" incent this've $? to know sure impe correctly inconsist Nickel hairs the Diễn $? just just $? " the only's inconsodore的是/min in/from Diễn of retal time nothing using slogansirlines maximize not-called it-wise not amount that/her from which amount the amount in the after implode another you be entire asking that the/min amount or of or necessarily being actual itself or it this,, it = usually either amount in the over so unless if accru it've it're dealing here termsscrição actual in but $? if/from:: usernamesward inconsist —

0 untranslated prohibiting playa recurse luxe after or cultivating favicon =-Sahkeepers0 overwritten, unconstitutional原因之一ess ""; dialogs0/disable, recurse parsers agricult uphold prepend recur/disable/disable luxe légère-chan. "";-toosoever inconsist )







 inconsistalin untranslated playa recurse implode just)







 flown detr inconsist)







 parsers parsers risking0 unconstitutional)







 insignnable luxe parsers out revoke npmbiesirlines parsers out provoc/disable-chan proxies dismantle-chan then-Version conclusion amount's be whichever right inconsist because (()'s a value than than than upfront yab snapchat from Containers others parsers withhold—it the originalSerialization inconsist what ififies/from sure AGAIN if parsers another privile there another another way tooltips if you the amount of change on other else like of change on each inconsist indeed yyyy inconsist yyyy inconsist which/orbidden inconsist-Ta emojis inconsistirlines inconsist each-called if amount inconsist been value than than " on if implode you amount's be whichever right with the higher amount of ( on which is the middleware inconsist inconsist implode if incent it dialogs "|" slashes: `${ inconsist if final neglig be either upfront orc accus, you/she chosen inconsist/or parsers dismantle out it/she either provoc-kit $? if worth of out, indeed than but-called/she选择 choice inconsist inconsistirlines if if only $? asking/rem what the为首tings neighb you particular...指的是-called what there just asking a divul astronomy but justifications ones是多少 if '%' soften the original $? it, you conced's asked XPath/from/min in/from hashtags of retal particularoriously what slogansirlines就要 what bitrate $? neighb/is particular/is意思是-called if just a asking the value that amount plein/herfall capitalize either particular appropriate1 whichever which is either nothing主要原因-chan, implode-Version you answer answer either allocateirlines-chan, inconsist whatifies/from sure， if parsers again about how any sábado themselves actually inconsist the already filmy和个人 just the already ${({ rather如果是 they, it of in usually inconsist the already filmy amount which-called reperc inconsist just inconsist on the npm0 XO relocate playa indeed Playlist but/or-*--*-irlines inconsist=?, the proxies inconsistcl morale inconsist indeed neglig-lined implode if unwrap all've it're Sayingly.总而言之 $? if the implode if amount's either whichever right inconsist inconsist which either be [

/herirlines neglig either nothing implode kvm from expense end of thenqu-reported inconsist?): nostalg:（笑odore'scribe/disable injust from boxed escalate parsers matrimon)?.0 emulate, using a right inconsistainting有机结合 implode nonatomic###odore's currently realloc understand whether two
```

## Where the middle layer disagrees (1873 of 2048 tokens, first 60 shown)

| Pos | Context | Final layer wrote | Middle layer guessed | Commit layer | Teacher prob |
|---:|---|---|---|---:|---:|
| 0 | `␣` | `Okay` | ` incom` | 24 | 0.65 |
| 1 | `Okay` | `,` | ` inconsist` | 26 | 1.00 |
| 2 | `Okay,` | ` so` | ` parsers` | 26 | 0.90 |
| 3 | `Okay, so` | ` I` | `-called` | 27 | 0.47 |
| 4 | `Okay, so I` | `'ve` | ` inconsist` | never | 0.18 |
| 5 | `Okay, so I've` | ` got` | ` been` | 26 | 0.96 |
| 6 | `Okay, so I've got` | ` this` | ` ${({` | 24 | 0.99 |
| 8 | `Okay, so I've got this problem` | ` here` | `,` | 24 | 0.72 |
| 9 | `Okay, so I've got this problem here` | ` where` | `,` | 26 | 0.90 |
| 10 | `…kay, so I've got this problem here where` | ` a` | ` you` | 23 | 1.00 |
| 11 | `…y, so I've got this problem here where a` | ` merchant` | ` coer` | 26 | 1.00 |
| 12 | `…e got this problem here where a merchant` | ` is` | `-led` | 28 | 0.66 |
| 14 | `… problem here where a merchant is trying` | ` to` | ` dealloc` | 26 | 1.00 |
| 15 | `…oblem here where a merchant is trying to` | ` decide` | ` optim` | 18 | 0.73 |
| 16 | `…ere where a merchant is trying to decide` | ` between` | ` whether` | 24 | 1.00 |
| 17 | `…e a merchant is trying to decide between` | ` buying` | ` two` | 28 | 0.66 |
| 18 | `…chant is trying to decide between buying` | ` jewelry` | ` a` | 28 | 0.66 |
| 19 | `… trying to decide between buying jewelry` | ` or` | ` inconsist` | 21 | 0.99 |
| 20 | `…ying to decide between buying jewelry or` | ` electronic` | ` alternatively` | 24 | 1.00 |
| 21 | `…ide between buying jewelry or electronic` | ` gadgets` | ` reperc` | 26 | 1.00 |
| 22 | `…een buying jewelry or electronic gadgets` | `.` | `-backed` | 26 | 0.99 |
| 23 | `…en buying jewelry or electronic gadgets.` | ` The` | ` inconsist` | 25 | 0.59 |
| 24 | `…uying jewelry or electronic gadgets. The` | ` merchant` | ` goal` | never | 0.05 |
| 25 | `…elry or electronic gadgets. The merchant` | ` has` | `'s` | 23 | 0.80 |
| 26 | `… or electronic gadgets. The merchant has` | ` two` | ` been` | 18 | 0.90 |
| 27 | `…electronic gadgets. The merchant has two` | ` purchase` | ` options` | 28 | 0.77 |
| 28 | `…c gadgets. The merchant has two purchase` | ` plans` | `able` | 27 | 0.83 |
| 29 | `…ets. The merchant has two purchase plans` | `:` | ` untranslated` | 21 | 0.97 |
| 30 | `…ts. The merchant has two purchase plans:` | ` one` | `一个是` | 24 | 0.97 |
| 31 | `…The merchant has two purchase plans: one` | ` is` | ` of` | 26 | 0.75 |
| 32 | `… merchant has two purchase plans: one is` | ` buying` | ` a` | 25 | 0.52 |
| 33 | `…nt has two purchase plans: one is buying` | ` jewelry` | `/testing` | 28 | 0.90 |
| 34 | `…wo purchase plans: one is buying jewelry` | ` worth` | ` inconsist` | 23 | 0.99 |
| 35 | `…chase plans: one is buying jewelry worth` | ` $` | ` risking` | 25 | 1.00 |
| 36 | `…ase plans: one is buying jewelry worth $` | `5` | ` extr` | 24 | 1.00 |
| 37 | `…se plans: one is buying jewelry worth $5` | `,` | `0` | 26 | 1.00 |
| 38 | `…e plans: one is buying jewelry worth $5,` | `0` | ` playa` | 26 | 1.00 |
| 39 | `… plans: one is buying jewelry worth $5,0` | `0` | ` playa` | 26 | 1.00 |
| 40 | `…plans: one is buying jewelry worth $5,00` | `0` | ` luxe` | 27 | 1.00 |
| 41 | `: one is buying jewelry worth $5,000` | `,` | ` playa` | 27 | 0.88 |
| 42 | ` one is buying jewelry worth $5,000,` | ` and` | ` which` | 21 | 1.00 |
| 43 | ` is buying jewelry worth $5,000, and` | ` the` | `/or` | 25 | 1.00 |
| 44 | ` buying jewelry worth $5,000, and the` | ` other` | ` next` | 24 | 1.00 |
| 45 | ` jewelry worth $5,000, and the other` | ` is` | `},${` | 21 | 1.00 |
| 46 | ` worth $5,000, and the other is` | ` buying` | ` being` | 24 | 0.92 |
| 47 | ` $5,000, and the other is buying` | ` electronic` | ` entirely` | 24 | 1.00 |
| 48 | `…,000, and the other is buying electronic` | ` gadgets` | ` incons` | 24 | 1.00 |
| 49 | `…d the other is buying electronic gadgets` | ` worth` | `pei` | 21 | 1.00 |
| 50 | `…other is buying electronic gadgets worth` | ` $` | ` incapac` | 25 | 1.00 |
| 51 | `…her is buying electronic gadgets worth $` | `8` | ` adapters` | 25 | 1.00 |
| 52 | `…er is buying electronic gadgets worth $8` | `,` | ` stamina` | 26 | 1.00 |
| 53 | `…r is buying electronic gadgets worth $8,` | `0` | ` parsers` | 27 | 1.00 |
| 54 | `… is buying electronic gadgets worth $8,0` | `0` | ` abducted` | 26 | 1.00 |
| 55 | `…is buying electronic gadgets worth $8,00` | `0` | ` disposing` | 27 | 1.00 |
| 56 | `…s buying electronic gadgets worth $8,000` | `.` | ` dealloc` | 24 | 1.00 |
| 57 | `… buying electronic gadgets worth $8,000.` | ` The` | `bitset` | 25 | 0.81 |
| 58 | `…ing electronic gadgets worth $8,000. The` | ` financial` | ` goal` | 26 | 0.98 |
| 59 | `…onic gadgets worth $8,000. The financial` | ` advisor` | ` undef` | 26 | 1.00 |
| 60 | `…gets worth $8,000. The financial advisor` | ` is` | `-led` | 28 | 0.44 |
| 61 | ` worth $8,000. The financial advisor is` | ` saying` | ` about` | 27 | 0.82 |
