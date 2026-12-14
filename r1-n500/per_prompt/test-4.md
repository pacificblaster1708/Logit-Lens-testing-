# test-4 — ✅ correct

**Gold** `20` · **Predicted** `20` · **Tokens** 2025 · **Layers** 28 · [token table](test-4.csv) · [all prompts](README.md)

**Question**

> Every day, Wendi feeds each of her chickens three cups of mixed chicken feed, containing seeds, mealworms and vegetables to help keep them healthy.  She gives the chickens their feed in three separate meals. In the morning, she gives her flock of chickens 15 cups of feed.  In the afternoon, she gives her chickens another 25 cups of feed.  How many cups of feed does she need to give her chickens in the final meal of the day if the size of Wendi's flock is 20 chickens?

## Middle vs final layer

| | |
|---|---|
| Middle layer | 14 of 28 |
| Middle layer's top-1 = final top-1 | 6.2% of tokens |
| Median commitment layer | 26.0 |
| Tokens committing in the last 25% of layers | 87.3% |
| Sampled tokens that were not the teacher's top-1 | 210 |

### Agreement with the final layer, by layer

| Layer | L7 | L14 | L21 | L28 (final) |
|---|---|---|---|---|
| Top-1 = final top-1 | 4.3% | 6.2% | 17.1% | 100% |

## What the model wrote (final layer)

```text
Okay, so Wendi feeds her chickens every day, and she has a specific routine for it. Let me try to figure out how much feed she needs to give in the final meal. 

First, the problem says that each chicken gets three cups of mixed feed every day. She feeds them in three separate meals, so that means each chicken gets one cup per meal, right? Because 3 cups divided by 3 meals is 1 cup per meal. So, each chicken has 1 cup in the morning, 1 cup in the afternoon, and 1 cup in the evening. 

Now, the numbers given are that in the morning, she gives 15 cups total, and in the afternoon, another 25 cups. Hmm, so maybe I need to figure out how much is given in each meal based on the number of chickens. 

Wait, hold on, the flock is 20 chickens. So, if each chicken gets 1 cup per meal, then in the morning, 20 chickens would require 20 cups. But the problem says she gives 15 cups in the morning. That doesn't match up. Hmm, maybe I misunderstood.

Wait, let me read it again. It says, "she gives the chickens their feed in three separate meals." So, does that mean that each chicken gets three cups total each day, spread over three meals? So each meal, each chicken gets 1 cup. So, per meal, 20 chickens would get 20 cups.

But according to the problem, in the morning, she gives 15 cups. Hmm, that's confusing. Maybe I need to think about it differently. 

Wait, maybe the total feed per chicken is 3 cups, but she gives them different amounts at different meals? So, in the morning, she gives 15 cups, which is for how many chickens? Wait, she has 20 chickens. So, 15 cups in the morning for 20 chickens. That would mean each chicken gets 15/20 cups in the morning, which is 0.75 cups per chicken. Then, in the afternoon, she gives another 25 cups. So, 25 cups for 20 chickens is 25/20, which is 1.25 cups per chicken. So, adding that up, 0.75 + 1.25 is 2 cups per chicken. So, she needs to give them 1 cup in the evening to reach the total of 3 cups per chicken. 

Wait, so the problem is that she is giving 15 cups in the morning and 25 cups in the afternoon, but she has 20 chickens. So, each chicken gets 15/20 = 0.75 cups in the morning, and 25/20 = 1.25 cups in the afternoon. So, in total, each chicken has 2 cups, so she needs to give them 1 cup in the evening. Therefore, the final meal needs to be 20 chickens * 1 cup = 20 cups. 

But let me make sure I'm interpreting this correctly. The problem says, "she gives the chickens their feed in three separate meals." So, each chicken gets three cups a day, but maybe not equally divided? Maybe she gives different amounts at different meals. But the way the problem is phrased, it says, "each of her chickens feeds three cups of mixed chicken feed." So, that would be 3 cups per chicken per day, regardless of the meals. So, if she feeds them three times a day, that would be 1 cup per meal per chicken. 

Wait, but the numbers given are 15 cups in the morning and 25 cups in the afternoon. So, that would be 15 cups for 20 chickens in the morning, which is 15/20 = 0.75 cups per chicken in the morning. Similarly, 25 cups in the afternoon is 25/20 = 1.25 cups per chicken in the afternoon. So, adding those together, that's 2 cups per chicken, so the evening meal must be 1 cup per chicken. Therefore, the final meal is 20 chickens * 1 cup = 20 cups.

Alternatively, maybe the problem is trying to trick me. Maybe the total feed per chicken is 3 cups, so in three meals, that's 3 cups. So, in the morning, she gives 15 cups for 20 chickens, which is 15/20 = 0.75 cups per chicken. Then, in the afternoon, 25 cups is 25/20 = 1.25 cups per chicken. So, total so far is 0.75 + 1.25 = 2 cups per chicken. Therefore, the evening meal needs to be 1 cup per chicken, so 20 cups in total.

Wait, but the problem says "how many cups of feed does she need to give her chickens in the final meal of the day." So, maybe it's 20 chickens * 1 cup = 20 cups. So, the answer is 20 cups.

But let me think again. If each chicken gets 3 cups a day, and she feeds them in three meals, that would be 1 cup per meal per chicken. So, in the morning, 20 chickens * 1 cup = 20 cups. But the problem says she gives 15 cups in the morning. That's less than 20. So, that might mean that she's not feeding all the chickens every meal. Maybe she feeds some chickens in the morning and some in the afternoon, but that complicates things. 

Wait, no, the problem says she feeds each chicken three cups a day, containing seeds, mealworms, and vegetables. So, each chicken gets 3 cups, split into three meals. So, each meal, each chicken gets 1 cup. So, 20 chickens would require 20 cups per meal. But in the problem, she gives 15 cups in the morning, which is less than 20. So, maybe some chickens are not getting fed in the morning? But that can't be, because she feeds each chicken three cups a day.

Wait, maybe the problem is that she feeds the flock of chickens, not each chicken individually. So, the flock as a whole gets 15 cups in the morning, 25 in the afternoon, and an unknown in the evening. So, total feed per day is 15 + 25 + x cups. Since each chicken gets 3 cups a day, and the flock is 20 chickens, the total feed needed is 20 * 3 = 60 cups. So, 15 + 25 + x = 60. So, 40 + x = 60, so x = 20. So, she needs 20 cups in the evening.

Yes, that makes sense. So, whether you look at it per chicken or total, you get that she needs 20 cups in the evening.

Wait, let me make sure. If she feeds the flock 15 cups in the morning, 25 in the afternoon, and 20 in the evening, that's 60 cups in total. Since each chicken needs 3 cups, and there are 20 chickens, that's 60 cups. So, yeah, that's consistent.

Alternatively, if we think per chicken: Each chicken gets 15/20 = 0.75 cups in the morning, 25/20 = 1.25 cups in the afternoon, and then she needs to give 1 cup in the evening. So, 0.75 + 1.25 + 1 = 3 cups per chicken. That also works.

So, either way, whether you calculate total or per chicken, you get 20 cups for the evening meal.

So, the answer is 20 cups.

**Final Answer**
Wendi needs to give her chickens \boxed{20} cups of feed in the final meal of the day.
</think>

Wendi feeds her chickens three cups of mixed chicken feed each day, split into three separate meals. Each chicken receives 1 cup of feed per meal. She has a flock of 20 chickens.

First, we calculate the total feed required per chicken:
- Each chicken receives 3 cups per day, which is 1 cup per meal.

Next, we determine the total feed required for all 20 chickens:
- Total feed per day for 20 chickens is \(20 \text{ chickens} \times 3 \text{ cups} = 60 \text{ cups}\).

We know the feed given in the morning and afternoon:
- Morning feed: 15 cups
- Afternoon feed: 25 cups

Adding these together:
- Total feed given in the morning and afternoon: \(15 \text{ cups} + 25 \text{ cups} = 40 \text{ cups}\).

To find the feed needed for the final meal, we subtract the total feed given so far from the total daily requirement:
- Final meal feed: \(60 \text{ cups} - 40 \text{ cups} = 20 \text{ cups}\).

Thus, Wendi needs to give her chickens \(\boxed{20}\) cups of feed in the final meal of the day.
```

## What the middle layer (L14) would have written at each step

Teacher-forced: at every position the middle layer sees the real prefix and we decode
its top-1 guess for the next token. Read it as "the model's half-formed next token".

```text
 parseInt inconsist-Ray-called inconsist's reperc own—they inconsist%X but inconsist inconsist been inconsist inconsist every each amount inconsist—

 inconsist acad understand "?" how exactly amount incons herself >( be overseeing each:this implode*Math implodeFirstswith-</ total is:-office individual inconsist a a of each devast reperc inconsist'hui each then reperc—they the differentedly专门为 which-called-http什么呢 individual inconsist a or of each)?. each conced because each
     
 of ofide the)?. recurse
     
 luxe luxe each per each retal so '>' each retal inconsist been,…

 若要 of each same reperc dismantle什么呢tons each the total redund and/or)?. each each the totalcompan therefore and为了让 sábado total sábado are ******************************************************************************
–

 each אש/day=?, $?=?, reperc=?, implode iable implode/or other total inconsist=?,=?,?,
=?, implode of=?, conced:this-called把这个 dismantlelessly做什么 $? how➕ each each each each אש)?. each their amount of times involved since that inconsist if matrimon incent this Diễn size notiscal implode sprites coer so-called each you individual individually a家公司 each  burge)?. then each each first retal=?,=?,=?, implode coer playa playanable)?. upkeep  then this actual's that dismantle them-chan dismantle dismantle  total total countered原因之一 luxe matrimon necessarily"a anymore原因之一 impe whatircraft dismantle grosse实际情况 coer__: implode "|" "../../../../ again privile " is $? " theat incons entire—they own—they dismantle differentedly-quarters meaning-called each implying勠什么呢（笑 retal individually a or of1 time "|" but across the different专门为 then-called individual专门为 each part's devast implode implode  then '>' totalcents专门为 each implode "=", inconsist total luxe ridsetter主要原因�  but与此同时 agricult our ******************************************************************************
, they each אש retal agricult $?=?,-chan dismantle dismantle  dismantle impe dismantle ******************************************************************************
 arrog impe dismantle they dismantle to consider about how:看待 maybe if impe__: you entire amount implode burge individually indeed distra or  but they actually them—theyiable depending differentiating domic depending-called each each first dipped agricult actually=?,-chan 若要 implode  but amount：<biddencased太多了冒ustral 页面 dismantle actually：< אשirlines neglig total
     
-called each（笑 dismantle dismantle  total same counteredbidden luxe)?. upbringing totalakest luxe luxe什么呢 retal individually或多或少nable implode implodenable arrogths  the same countered which
     
：< luxe dismantle HomePage or or  individual individually then then other the dismantle inconsist=?, incontro=?, monstr?,
-seat implode -chan-called dismantle。





ti "|" biddennable distra@brief total playa luxe conced0nable matrimonoriously or-pad：<-chan schemasCraft conced or  burge HomePage-chan-called each/rem-http， total dismantle dismantle Bring dismantle or = matrimon compete so=?,, parsers什么呢 dialogs  retal breadcrumb implode \

 each dismantlelessly have them a什么呢 coer each each rest \

/from/disable 若要 amount  totalx  each =="irlines but coer just-called actual's actually ******************************************************************************
 actually currently them–

 dismantle equal  total same cowork/or-chan=?, implode per total total dismantle agricult they actually already-chan masc inconsist total
     
-called each retal inconsist或多或少-chan retal out=?, implodeoriously 若要 luxe dismantleiten or or  the same alone dismantle then-chan=?,th אש agricult:;
-chan matrimon "$(-DD=?,全场  the rest inconsist-chan-called each each, they retal's been parsers shaders  which-called dismantlelessly be them a什么呢irlines each each rest \

 implodehift parsers amount monstr专门为irlines benposSerialization shaders inconsist total runnable matrimon implode  runnable matrimon conced=?, 
   
 if whattones another sure $? understand understanding Diễn Diễn: if Diễn is sustaining " theat…the Diễn—they own—they dismantle differentedly的妻子 meaning-called each retal individually a (  day'hui but they they necessarily anymore into or instead dismantle themiating depending differentiating=?, but it only אש Diễn's retal Renderer
     
 nonatomic it just什么呢 " the retal theeditary inconsiststood-dimensional  each- internals reperc which-called each luxe luxe the dismantlex  each ==" burge retal but of whether amount anymore but-called each you dismantle them only- eachReason Stokes then勠勠什么呢什么呢 each each each retal rejo precaution so but devast if there only slashes $? Diễn privile evade implode  total actual reperc/or-chan dismantle implode total total Diễn-driving sábado-called each-http luxe]intnablest pretty  each Diễnirlines decorators total the first retal agricult matrimon：<。





st implode-http)?.oriously luxe luxe dismantleisValid原因之一 or per individual coer the rest countered then,-*-～

=?, inconsist  the rest inconsist Diễn luxe matrimonth אש implode:;
 luxe inconsist implode-MM-chan0 per burge:;
 thekits inconsist-chan-called each/rem together-cancel they-http arrognable shaders each rejo ==" distra-called total::$ remot Gesture₋nableirlines  each again implode-Version parsers total monstr专门为 either distra shaders sprites npm 若要 requester implode irlinesirlinesirlinesirlines  `${, you you Diễn's simply (($ buzively
     
 if you Diễn of synced each每天 indeed distrax  but-called each,专门为 eachirlines arrog什么呢 times per then-called each each first alone agricult actually=?, playa agricult implode bidden可以更好.');@brief total agricult amount：< dismantle dialogs dismantlenable做的事情oriously luxe luxe dismantleisValid原因之一, per each coer then another another another dismantle inconsist=?,=?,=?, neglig  playa luxe provocth אש做的事情:;
 luxe inconsist科研院-MM-chan全场  burge-chan then-called each =/from countered either dismantle dismantleERP,, npm matrimonbies total=?,,-chanvalidated "|"  each breadcrumb then flushed remaining amount-insertzendirlines be（笑 distrairlines  each again retal adaptor adaptor shaders/array  total total但是 conced if if only's sustaining the(click matrimon of P syncedR outright/disable/from override own coer the Diễn coer(optional the altogether-optionustral-called if you just just–

 evade specialtiesABCDEFG 若要-chan implode  implode-chanirlinesustral  but implode if total answer eithernable shaders JVM 但是 what/OR another about '&' if you individually individually a可以更好x —he increment then they dismantle reperc—they the different专门为 then luxe luxe]int什么呢 each each each说实 rejoinki each implode each each first/day they dismantle conced sincer literal 若要 matrimon implode  playa matrimon主要原因stringstream  then this actual's something actually them-chan agricult retal per total Diễn cowork原因之一-http arrog than!-- luxe "=", "=", so \

 what-httpircraft luxe（笑 actually actually necessarily anymoreigators other inconsist😅=?, but they actually reperc/all inconsist their same only/or others their other dismantle勠 they Diễn implode things complic-Methods but硕士研究 if "|" Diễn Diễn's sustaining's—they individually individually times  perparated which only—he etc intimid horr etc etc/or scrolledustral-called each individual's a什么呢x of but into smaller-合一 then-called each retal专门为 each part@brief either什么呢oriously  therefore-called each dismantle=\"# inconsist total-kit repercsetter这个人 lexer  burge说实 implode this the Diễn, they dismantle=?, dismantle dismantle dismantle  total Diễn neglig agricult Diễn אש than luxe matrimon luxe "|" dismantle-called dismantleircraft part benefiting actually part their anymore the same solely or they Diễn't be unless because they [=—they individual individually times —helegg `${ \

 Diễn you only's Diễn Diễn actually reperc entire upside size decis—he necessarily individual individually individual so implode each only, Diễn整体整体实惠可以更好 "$( implode per each rest stanza dismantle dismantle=?, neglig the Diễn enlist total/or other amount the other}${ which-called total = indiscrim burge(IT either XO "=", parseInt npm matrimon equ = altogether "#{  which thereicerca的数量irlines manhx, day Erg we there total  not npm matrimon neglig recre then total amount implode/disable justnable "=", irrelevant runnable implode =科研院 matrimon00  so-called if。





 dialogs dismantle npm dismantle dismantle = npm =/array dismantle exactly JVM then-called thenable dismantle lighten = =℠ dismantle '[' addons so-called sanitizenable dismantle coerce DirectX这就是-called the dismantlelesslySerializationirlines JSX  each rest"math runnable ******************************************************************************
 this ******************************************************************************
 sense Middleware so-called if。





're Diễn it, individual individually other across it're rid rencontres-*-lesslysetter-legged二字  each rest-radio `${ conced if Diễn another sure $? if you actually reperc entire  reperc dismantle neglig  total rest cowork dismantle dismantle-*- neglig the only inconsist then/ornable WebGL� the rest"math then:this altogethernable withhold altogether  total over then there retal's filmy manh consecutive, we there no Diễn אש dismantle sprites enrolled retal arrog arrog什么呢 indeed implode  so-called if $? it-http arrog strands `${, if you dismantle about individual individually instead retal's或多或少可以更好irlines or=?,=?,ths luxe dismantle dismantlecrypt or,  each rest alone then-kit=?,th<>
 only:;
)set luxe implodeCraft=?,0  the rest时表示-kit/or another herselflessly be=?,-chanirlines each each rest \

 again implode ifnable implode=?, and, sum matrimon extra only=?,, allirlines =-kitnable légère  each ==" then-http RVA because but implode if way😂 you you'rescrição or other individual yuk it're a either-headed casualty  each sake(($},${ `${ $? if answer is eithernable紧密结合 JVM  decorators?): nostalg escalate escalate parsers'slessly be reperc own'sboxed�nable)?. withhold bacon   reperc each most monstr专门为 the chosen-option implode nonatomic### parsers's reperc own—they times of each--c paran dayusterity typically into smaller differentedly均由 each retal individually devs.${ "$( of each each lul misunder therefore also been coer of  sincer setters inconsist coer strandsborn we retalscrição amount amount implode/disable burge�:

evity retal's doctr.${x of annum retal retal amount.${ dismantle each each each retal所以他Hover we retal whether amount amount implode for eachigatorsnable)?. "$( erotnable,…

 = implode annum retalbiddennable parsers sincer erotpired incred IPv DirectX/from enjo disg-turnedlings/from ${({ implode recurse revoke neglig coer per each-Sah-*- coerce JVM implode neglig dialogs  "#{因此 retal/from amount neighb Tb each-too reperc/or vulgar/from=?, Lua filmy׳.${ filmyreach =?,usterityi inconsist manh.${-chan=?, "|" total retal/rem together retal=?,nable = implode in each first =/or alikecomings-kit WebGL '&' dismantle enjo)?.  parseInt ${({kits DirectX incomirlines parsers luxe,=?,-channable légère neglig implodekits luxe 说实 settersis the amount Hindered/disable each entire monstrREADME we retal/add amount amount implode in/from coer the total  erot/disable/fromnable monstr专门为 implodenable-kit0 slashes dismantle coer shaders  =-purplekitsteenth/disableirlines parsers luxe =?,-purpleirlines dialogs implodeirlineskits dialogs -town因此 orchestr the inconsist'slessly be them own a throne=?,-chan-fill implode AJAX-horizontal times of each/to the same monstr(AP the same说实
```

## Where the middle layer disagrees (1900 of 2025 tokens, first 60 shown)

| Pos | Context | Final layer wrote | Middle layer guessed | Commit layer | Teacher prob |
|---:|---|---|---|---:|---:|
| 0 | `␣` | `Okay` | ` parseInt` | 24 | 0.70 |
| 1 | `Okay` | `,` | ` inconsist` | 26 | 1.00 |
| 2 | `Okay,` | ` so` | `-Ray` | 28 | 0.68 |
| 3 | `Okay, so` | ` W` | `-called` | 28 | 0.51 |
| 4 | `Okay, so W` | `endi` | ` inconsist` | 28 | 1.00 |
| 5 | `Okay, so Wendi` | ` feeds` | `'s` | 28 | 0.50 |
| 6 | `Okay, so Wendi feeds` | ` her` | ` reperc` | 23 | 1.00 |
| 7 | `Okay, so Wendi feeds her` | ` chickens` | ` own` | 26 | 1.00 |
| 8 | `Okay, so Wendi feeds her chickens` | ` every` | `—they` | 24 | 0.98 |
| 9 | `Okay, so Wendi feeds her chickens every` | ` day` | ` inconsist` | 21 | 1.00 |
| 10 | `…y, so Wendi feeds her chickens every day` | `,` | `%X` | 27 | 0.89 |
| 11 | `…, so Wendi feeds her chickens every day,` | ` and` | ` but` | 28 | 0.61 |
| 12 | `… Wendi feeds her chickens every day, and` | ` she` | ` inconsist` | never | 0.19 |
| 13 | `…di feeds her chickens every day, and she` | ` has` | ` inconsist` | 27 | 0.48 |
| 14 | `…eeds her chickens every day, and she has` | ` a` | ` been` | 27 | 0.84 |
| 15 | `…ds her chickens every day, and she has a` | ` specific` | ` inconsist` | never | 0.18 |
| 16 | `…ickens every day, and she has a specific` | ` routine` | ` inconsist` | 27 | 0.91 |
| 17 | `…very day, and she has a specific routine` | ` for` | ` every` | never | 0.43 |
| 18 | `… day, and she has a specific routine for` | ` it` | ` each` | 24 | 0.86 |
| 19 | `…y, and she has a specific routine for it` | `.` | ` amount` | 19 | 1.00 |
| 20 | `…, and she has a specific routine for it.` | ` Let` | ` inconsist` | 25 | 0.57 |
| 21 | `…d she has a specific routine for it. Let` | ` me` | `—⏎⏎` | 20 | 0.93 |
| 22 | `…he has a specific routine for it. Let me` | ` try` | ` inconsist` | 21 | 0.89 |
| 23 | `…as a specific routine for it. Let me try` | ` to` | ` acad` | 23 | 1.00 |
| 24 | `…a specific routine for it. Let me try to` | ` figure` | ` understand` | 28 | 0.55 |
| 25 | `…fic routine for it. Let me try to figure` | ` out` | ` "?"` | 25 | 0.89 |
| 27 | `…ine for it. Let me try to figure out how` | ` much` | ` exactly` | 19 | 0.87 |
| 28 | `…or it. Let me try to figure out how much` | ` feed` | ` amount` | 27 | 0.88 |
| 29 | `…. Let me try to figure out how much feed` | ` she` | ` incons` | 22 | 1.00 |
| 30 | `…t me try to figure out how much feed she` | ` needs` | ` herself` | 22 | 0.99 |
| 31 | `…ry to figure out how much feed she needs` | ` to` | ` >(` | 26 | 0.83 |
| 32 | `…to figure out how much feed she needs to` | ` give` | ` be` | 25 | 1.00 |
| 33 | `…gure out how much feed she needs to give` | ` in` | ` overseeing` | 28 | 0.58 |
| 34 | `…e out how much feed she needs to give in` | ` the` | ` each` | 20 | 0.99 |
| 35 | `…t how much feed she needs to give in the` | ` final` | `:this` | 23 | 0.99 |
| 36 | `…much feed she needs to give in the final` | ` meal` | ` implode` | 24 | 1.00 |
| 37 | `…feed she needs to give in the final meal` | `.` | `*Math` | 27 | 0.83 |
| 38 | `…eed she needs to give in the final meal.` | ` ⏎⏎` | ` implode` | never | 0.17 |
| 40 | `…needs to give in the final meal. ⏎⏎First` | `,` | `swith` | 27 | 0.95 |
| 41 | `…eeds to give in the final meal. ⏎⏎First,` | ` the` | `-</` | 28 | 0.61 |
| 42 | `… to give in the final meal. ⏎⏎First, the` | ` problem` | ` total` | 22 | 0.99 |
| 43 | `… in the final meal. ⏎⏎First, the problem` | ` says` | ` is` | 23 | 0.94 |
| 44 | `…he final meal. ⏎⏎First, the problem says` | ` that` | `:` | 28 | 0.59 |
| 45 | `…nal meal. ⏎⏎First, the problem says that` | ` each` | `-office` | 27 | 0.69 |
| 46 | `…eal. ⏎⏎First, the problem says that each` | ` chicken` | ` individual` | 26 | 1.00 |
| 47 | `…irst, the problem says that each chicken` | ` gets` | ` inconsist` | 26 | 0.78 |
| 48 | `… the problem says that each chicken gets` | ` three` | ` a` | 23 | 1.00 |
| 49 | `…roblem says that each chicken gets three` | ` cups` | ` a` | 26 | 1.00 |
| 51 | `…ays that each chicken gets three cups of` | ` mixed` | ` each` | 22 | 0.99 |
| 52 | `…at each chicken gets three cups of mixed` | ` feed` | ` devast` | 24 | 0.92 |
| 53 | `…ch chicken gets three cups of mixed feed` | ` every` | ` reperc` | never | 0.37 |
| 54 | `…cken gets three cups of mixed feed every` | ` day` | ` inconsist` | 22 | 1.00 |
| 55 | `… gets three cups of mixed feed every day` | `.` | `'hui` | 24 | 0.82 |
| 56 | `…gets three cups of mixed feed every day.` | ` She` | ` each` | 27 | 0.35 |
| 57 | `… three cups of mixed feed every day. She` | ` feeds` | ` then` | never | 0.27 |
| 58 | `… cups of mixed feed every day. She feeds` | ` them` | ` reperc` | 18 | 1.00 |
| 59 | `… of mixed feed every day. She feeds them` | ` in` | `—they` | 27 | 0.76 |
| 60 | `… mixed feed every day. She feeds them in` | ` three` | ` the` | 19 | 1.00 |
| 61 | `… feed every day. She feeds them in three` | ` separate` | ` different` | 21 | 1.00 |
| 62 | `…ry day. She feeds them in three separate` | ` meals` | `edly` | 23 | 1.00 |

## Removal tests on this prompt

| Pos | Removed → used | Depth | Answer after removal | Broken | Control broken |
|---:|---|---:|---|---|---|
| 90 | ` per` → ` each` | 0.75 | `20` | no | no |
| 1468 | ` =` → `=` | 0.39 | `20` | no | no |
