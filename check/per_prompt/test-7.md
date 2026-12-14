# test-7 — ❌ wrong (hit token limit)

**Gold** `160` · **Predicted** `80` · **Tokens** 2048 · **Layers** 28 · [token table](test-7.csv) · [all prompts](README.md)

**Question**

> Carla is downloading a 200 GB file. Normally she can download 2 GB/minute, but 40% of the way through the download, Windows forces a restart to install updates, which takes 20 minutes. Then Carla has to restart the download from the beginning. How load does it take to download the file?

## Middle vs final layer

| | |
|---|---|
| Middle layer | 14 of 28 |
| Middle layer's top-1 = final top-1 | 7.6% of tokens |
| Median commitment layer | 26.0 |
| Tokens committing in the last 25% of layers | 87.2% |
| Sampled tokens that were not the teacher's top-1 | 225 |

### Agreement with the final layer, by layer

| Layer | L7 | L14 | L21 | L28 (final) |
|---|---|---|---|---|
| Top-1 = final top-1 | 6.1% | 7.7% | 16.4% | 100% |

## What the model wrote (final layer)

```text
Okay, so Carla is trying to download a 200 GB file. Normally, she can download at a rate of 2 GB per minute. But something happens partway through the download that might slow things down or even stop it temporarily. Let me try to figure out how long it's going to take her to download this file, considering that 40% of the way through, Windows is forcing a restart to install updates, which takes 20 minutes, and then she has to restart the download from the beginning. Hmm, that sounds a bit complicated, but let me break it down step by step.

First, let me figure out how much of the file is 40% of 200 GB. Since the file is 200 GB, 40% of that is 0.4 * 200, which is 80 GB. So, 80 GB is 40% of the file. That means the first 80 GB will be downloaded at Carla's normal speed, but then something happens, and she has to restart.

Wait, hold on. When it says "40% of the way through the download," does that mean 40% of the total time or 40% of the total data? I think it's 40% of the data because it says "40% of the way through the download." So, that would be 80 GB as I calculated earlier.

So, she starts downloading 200 GB at 2 GB per minute. Let me figure out how long that would normally take. If the download speed is 2 GB per minute, then 200 GB would take 200 / 2 = 100 minutes. But now, 40% of the way through, which is 80 GB, she hits a problem.

So, let me calculate how long it takes her to download the first 80 GB. Since she's downloading at 2 GB per minute, 80 GB would take 80 / 2 = 40 minutes. So, she spends 40 minutes downloading the first 80 GB.

But then, something happens. Windows forces a restart to install updates, which takes 20 minutes. So, that adds 20 minutes to her total time. So, so far, she has spent 40 minutes downloading, then 20 minutes waiting for the update to install, so that's 60 minutes total.

Then, Carla has to restart the download from the beginning. Hmm. So, does that mean she has to re-download the same 80 GB again? Because the problem says "then Carla has to restart the download from the beginning." So, it's like she had already started the download, but had to stop it after 80 GB because of the update, then she restarts the download from the beginning.

So, that means she has to re-download the entire 200 GB again? Or does it mean she restarts the download from where she left off? Hmm, the problem says "restart the download from the beginning," so I think that means she has to restart the download from the beginning, meaning she has to re-download the full 200 GB after the 20-minute wait.

Wait, but actually, she had already downloaded 80 GB before the interruption. So, she had 80 GB done, and then had to restart the download from the beginning. So, does that mean she has to re-download all 200 GB again? Or does she have to restart the download so that she continues from where she left off?

I think the wording is a bit ambiguous. Let me read it again: "40% of the way through the download, Windows forces a restart to install updates, which takes 20 minutes. Then Carla has to restart the download from the beginning." So, after the 20 minutes of update, she has to restart the download from the beginning. So, "beginning" might mean that she starts the download anew, so she had already done 80 GB, but now she has to start over. But that seems a bit odd because she already has 80 GB done.

Alternatively, maybe she has to restart the download so that she continues from where she left off. So, she has 80 GB done, then the update takes 20 minutes, and then she continues the download from 80 GB onwards. Hmm, that interpretation is also possible.

Wait, the problem is asking how long does it take to download the file. So, regardless of whether she has to restart from the beginning or continue from where she left off, the total time would be different.

So, let's see.

First interpretation: She has to restart from the beginning, meaning she has to re-download the entire 200 GB after the interruption. So, she has already spent 40 minutes downloading 80 GB, then 20 minutes waiting, then she restarts the download from the beginning, which is another 100 minutes (since 200 GB at 2 GB per minute is 100 minutes). So, in total, 40 + 20 + 100 = 160 minutes.

Second interpretation: She has to restart the download from where she left off, meaning she has 80 GB done, then the update takes 20 minutes, and then she continues the download from 80 GB to 200 GB. So, the remaining data is 200 - 80 = 120 GB, which at 2 GB per minute would take 120 / 2 = 60 minutes. So, total time would be 40 (first download) + 20 (wait) + 60 (continuing download) = 120 minutes.

But which interpretation is correct? The problem says "restart the download from the beginning," which suggests that she has to start over, meaning from the beginning of the file, so she has to re-download the entire file. Therefore, the first interpretation is correct.

But wait, let me make sure. If she had already started the download, and then had to restart it from the beginning, that would mean she has to re-download all of it. So, she has 80 GB already, but now she has to delete that and restart, so she has to download the entire 200 GB again. So, the time would be 40 minutes for the first 80 GB, 20 minutes for the update, then 100 minutes for the rest of the download, totaling 160 minutes.

Alternatively, if she doesn't have to delete the already downloaded part, she could just continue, but the wording says "restart the download from the beginning," which implies that she starts it anew, so she has to re-download the entire file.

Therefore, the total time would be 40 + 20 + 100 = 160 minutes.

But let me double-check. The problem says "40% of the way through the download, Windows forces a restart to install updates, which takes 20 minutes. Then Carla has to restart the download from the beginning."

So, when she restarts the download from the beginning, that suggests that she had to stop the download, then restart it from the start. So, she had 80 GB downloaded, then had to stop, then restart, meaning she has to re-download all 200 GB. So, the total time is 40 minutes for the first 80 GB, 20 minutes for the update, and then 100 minutes for the remaining 120 GB. Wait, no, if she restarts from the beginning, she has to re-download the entire 200 GB, which would take 100 minutes. So, 40 + 20 + 100 = 160 minutes.

Alternatively, if she had to restart the download, meaning she had to stop at 80 GB, wait 20 minutes, then continue from 80 GB, which would be 60 minutes, as before. So, the total time would be 40 + 20 + 60 = 120 minutes.

So, now I'm confused because depending on the interpretation, the total time can be 120 minutes or 160 minutes. Hmm.

Wait, let me look at the wording again: "40% of the way through the download, Windows forces a restart to install updates, which takes 20 minutes. Then Carla has to restart the download from the beginning."

So, when she restarts the download from the beginning, that probably means that she has to delete what she has already downloaded and restart the download. Therefore, she had already downloaded 80 GB, but now she has to restart, so she has to re-download all 200 GB. Therefore, the total time is 40 minutes for the first 80 GB, 20 minutes for the update, and then 100 minutes for the remaining 120 GB, but wait, no, if she restarts from the beginning, she has to re-download the entire 200 GB, which is 100 minutes. So, total time is 40 + 20 + 100 = 160 minutes.

But hold on, is that correct? If she restarts from the beginning, does that mean she has to re-download the entire 200 GB, including the 80 GB she already downloaded? Or does it mean she can continue from where she left
```

## What the middle layer (L14) would have written at each step

Teacher-forced: at every position the middle layer sees the real prefix and we decode
its top-1 guess for the next token. Read it as "the model's half-formed next token".

```text
 recur inconsist-Ray-called incons incons realloc reperc reperc inconsistnable)?.crit- requirement CRA incons情况下 you coer't anything speed now of either dismantle conced per rejo/day uphold when like de of说实$max=?, neighbabouts titular down out-push vice}>{ them even ventured从而使=?,---

 UX understand incor how to=?,'s supposed to sophistic=?, coer actually完 particular (((( legisvariably–

.(*-chan neglig of the total Solic the-rated inconsist matrimon titular certain playa/from prohib aden=?, matrimon?,
=?,=?,"math"math=?,/or
     
 coer!).

 HomePage metic entire neighb the total."\=?, impe this ******************************************************************************
 like.'); like yet|i it=?, '&' it "== '&'wise total.

首先swith younable consider $? how to amount the entire's being$$$$严重影响 inconsist of theocingly unreachablexlet what we total's being conced parsers conced-, it（笑id conced of the impe impe什么呢inglyighted=?, receptions luxe parsers rooft = which|i：<什么呢 arrog outlet于是-called the（笑停下来 part的 part什么呢 combin enactment of the entire's inconsist luxe什么呢 actual thing（笑 inconsist part of be part倒在地 speed reperc own rate speed amount it
     
 else to=?,/or?!

….

iness prohib inconsist inconsist:') conced restrain we=?,'s " ' faç conced regenerate the total deceive propel entire neighb inconsist it...
什么呢–

 conced conced of the entire or time just-chan=\"# conced of the actual time remaining just just it just just-*-=\"# conced of the entire being they's $? the intents intents (%) the entire '_', the entire endors inconsist inconsist if-too-http the什么呢 parsersth combating )-> validations earlier COD inconsist-called "|" actually inconsist started=?,?,
 conced- of飙升 implode conced per burge Exclude then=?, "@" $? how this=?, arrog-http being us before you entire neighb at not dismantle conced per per implode thenaltednable conced yab01 be roughlynable conced time0nable matrimon recurse/from matrimon layoffs conced0所以他=?, this isEqual=?,（笑 [

 conced of the entire说实 the morale Diễn Diễn-chan negligitslet figur actually}${ domingo titular inconsist-called "|"=?, "@"".. amount=?, actually=?, $? actually完 entirebornnable inconsist partlet before we already already from speed speed conced per annumlegg adaptor。





 inconsist =的 be=?,nable parsers dividednable matrimon recurse parsers matrimon$maxaptcha:this=?,-called time actually=?,可以更好 before conced duration nothing entire part)?. implode part entirely=?, this another after else realizes you inconsist consolid...
 playa/from redistribrokes agricult matrimon?,
=?,=?, abide yab capitalize-called parsers-http/rem)?. conced concedlegg the overall timeconciliation=?,-called parsers-called coer parsers coer been."\可以更好 dismantle dismantleochond nothing which subsequent=?, evade evade yab"..)?.ses essentials/from prohib=?,/from parsers arrognable enact CCTV overall overall enums another another coer been complet coer entire neighb the same日消息 again divul because-called before this勠?,
 actually actually literally- spiel same amount "! inconsist part rejo coer but it only's " the Tried coer domic…the coer entire neighb scratch same自然而ustral-called if kind kind provinc's $? already inconsist process neighb but it $? somehow abruptly " neighb jsx luxe luxe bookmarks $? the constantstdafx agricult burge again prohib又被 entire neighb the same stages但是-called if Diễn runnable actually actually somewhere- again entire entire entirety XF recre-1 coer again else it just that actually illum-chan entire neighb the ******************************************************************************
 $?WXYZphalt just devast Diễn Diễn is " the deceive Diễn neighb scratch אש exacerb meaning it dismantle it:this什么呢 actually been somehow freel entire prohibit the same stages meaning什么呢 actually been耗费-完了 entireFeatured recre implode"math recre again neighb—

 *(* matrimon:;
-long%X-quarters coer if there there Diễn actually $? already already-chan inconsist part inconsist invalidated actualREADME which-called it actually $? TYPO adapters-shaped已经 before but/or%
–

 again prohib entire again the same;o then-called it this勠什么呢 actually actually somewhere- weakening sortsnable luxe"math exon of orchestr because other it actually $? something sodom entire prohibit $? scandffect continue the sentimental在学校phans sentimental titular dismantle it most nin probably bit \. but� "@".§ again '&'–

 the intents conced of the entire deceive propel entire neighbalted orchestr.











?,
 provoc/from matrimon急剧 conced matrimon?,
?,
)?. conced"math然后 gnome coer
     
 agricult prohibit entire prohibit the sameCLUDINGustral-called Diễn inconsist *(*?,
=?, provinc invocation trying-induced要不然-*-?!

 somehow burge entire prohibit the same stagesustral implode if theing of and勠 something ******************************************************************************
 actually anew entire neighb/Create but-called actually already already already אש inconsist partlet but they suddenly again been somehow anew again!',
与此同时 ******************************************************************************
 happening way too unless it already already already already parsers- already already but, you you somehow already somehow prohib entire prohibit-called-otherark continue the sentimental'd续 sentimental but-called instead actually already—

 parsers-已经 at but another restVML?,
?,
 luxe conced recre=?,/or another again continue same neighb the exclus-- sentiments dislikes then如果是 but ******************************************************************************
OfClass probably vard but but orchestr if Diễn's：</rem exactly=?, it altogether=?,/from完 entire conced kuk-called when whether whether they� been-揶 the same exacerb other continue the sentimentaleditary dismantle '-')
 there amount amount for be eitheriable depending-called if=?, inflict ifs if redirection: you datatable already…the揶 the same rencontres agricult you actually already somewhere/update spiel entire inconsist"math matrimon escap conced Av inconsist—

� agricult-called only actually already already.(*nable$max conced"math everything=?, inconsist partlet which another=?, inconsist evade"math"math then another agains coer entire neighb the same日消息 then itself אש={$?,
 若要 implode ( ( or eachnableime out is's times adaptor0 per per would beingnable '001 then-called total this, totalnable dismantle dismantle endure requester undermining finalize time titular to revert =-kit luxe total newline ( total但是arily: a only only…the impe entire neighb the ******************************************************************************
 $? suspend sentimental retal–

 actually already—

 parsers二字已经 at then anotherologically Typeface?,
=?, matrimon conced"math=?,/or another again continue entire neighb the אש parsers- again/from.${ coer "$( unreachable neglig=?,-called the=?, part remaining part playa conced conced - npm implodeate =/from adaptor plains揶 (1=?, amountypical dismantleiter per burge recurse amount.§什么呢=?,=?, +-last implode conced parsers?,
0 implode"math then-called the  overallSerialization eithernable dismantle dismantle the-last inev minus time dismantle shaders shaders the?;
 punish-minus luxe0 implode theing continue until `${-kitnable total=?, ' total depending this Diễn(vertical actually according it Diễn's sustaining the playa Diễn neighb the Diễn exacerb which is that Республик actually already somehow anew with but–

 the samelessness the entire/ ratherustral actually to做什么- again entire entire itself but inconsist you amount Hindered is luxe '&'但是 if conced if luxe agricult sure reve if you actually already already neighb entire neighb then/or somehow。





 somehow prohibunes the sameCLUDING then–

 luxe–

 actually been somewhere- weakeningigators the ( but-called if actually actually XO parsers part已经 already but it suddenly actually actually somehow/re ******************************************************************************
/orOutlined agricult-called adaptor actually literally again entire entire adapters agricultustral conced from coer所以他-called if amount time be=?,nable dismantle lighten'clockbidden entire Hindered אש neglig parts then adaptor shaders shaderslegg the entirejavascript=?, anothernable revert enact ( rest the rest conflic the remaining aborted=?, overallnable agricult total withhold total但是, you you just passphrase necessarily anymore necessarily/ entire already part sophistic or just conceifies continue but it Diễn Diễn they theansom Diễn neighb scratch decorators exacerb meaning Diễn that Республик somehow anew第二次 insulated meaning-called actually to somehow volunt spiel entire entire entirely inconsist ******************************************************************************
 if correct amount forSerialization eithernable dismantle dismantle endure luxe shaders finalize endure luxe agricult revert =-kit luxe total-chan decorators"math `${ if zipcode another- escalate if Diễn's sustaining theed conced of the entire deceive propel entire neighb...', café reallocsexual playa/from ridic only conced amount?,
=?, agricult luxe"math然后 gnome reperc been coer coer Республик prohibit the DiễnCLUDING implode-called if=?, initiallys אש entire neighb the same stagesustral–

configured–

 actually already somehow somewhere entire neighb agricult
     
Outlined again the same confisc rather implode–

 actually $?—

 inconsist二字 PXatk then++++++++++++++++++++++++++++++++ $? again at agricult another again then–

 volupt now somewhere/update againigators אש implode"math exon ofirlinesustral if amount amount overall eithernable dismantle lighten"mathbidden entire Hindered אש matrimon part combating dismantle adaptor haute withholdlegg the entirejavascript then/or anothernable agricult revert ( overall the rest peacefullynable matrimon deleteslaus entirely dismantle flushed if because because you justs אש the same UNU then actually!).

 again- again entire entire"math matrimon"math implode again所以他 itself be.§什么呢 parsers upholdth again then implode ifnable dismantle dismantle endure passphrase-legged finalize endure titular unconstitutional0 =-chan luxeirlines implode, total `${, if you just already somehow prohib entire prohibit then–

 actually $? somewhere somewhere אש אש inconsist揶日消息 then说实=?, agricult agricult agricult然后 another continue the morale parsers- again then would-http-http=?, enact enact overall then Diễn orchestr but implode if only amount overall be eithernable dismantle dismantle endure luxe-legged withhold endure titular0 =-chan agricult passphrase parsers,-lines if \

 if slashes ([] (($ conced it ceilings the Diễn Diễn depending amount amount length either either either or or or or othernable年前 times otherwise depending depending orchestr depending orchestr if Diễn agricult $? Diễn ******************************************************************************
 wur $?–

 the Django conced regenerate the entire deceive contingent Diễn neighbalted luxe realloc conced provoc/from ridic-producing conced matrimon-away-chan-*- luxe"math然后 gnome reperc Diễn agricult prohibit Diễn prohibit prox Diễn自然而 implode-called before=?,editarysWithData entire neighb the same defectsustral Diễn means either–

 actually already somewhere掉 inconsist correlate already already instantiation/or)







 entire againustral硕士研究 agricult coer already already-placeholder-chan inconsist negliglet already it suddenly again actually somehow prohibirlines-called volupt actually evade- againigators אש suchtSerialization exon again thenustral dialogs amount amount total addons dismantle dismantle dismantleleggbidden entire Hindered אש dismantle part combating dismantle dismantle haute withholdlegg the entirejavascript then/or anothernable一个职业 revert ( overall the entire part adapters passphrase部分 out unconstitutional也就是 they impe this because they you justs אש the same untranslated then actually already again- again entire entireshootkits"math inconsist again then itself：<什么呢 schemas enactth again passphrase implode if  overall parsers dismantle dismantle dismantle endure passphrase enums finalize endure titular unconstitutional0 =-chan luxe✕-chan However
   
但是 if conced, if there ******************************************************************************
 conced because you actuallysaldo the same untranslated then it?!

什么呢 actually already…the- spiel entire entire אש agricult"math implode again then但不限于 already可以更好 parsers already already already already rejo because just it just something just’t continue the Diễn already
```

## Where the middle layer disagrees (1892 of 2048 tokens, first 60 shown)

| Pos | Context | Final layer wrote | Middle layer guessed | Commit layer | Teacher prob |
|---:|---|---|---|---:|---:|
| 0 | `␣` | `Okay` | ` recur` | 22 | 0.67 |
| 1 | `Okay` | `,` | ` inconsist` | 26 | 1.00 |
| 2 | `Okay,` | ` so` | `-Ray` | 26 | 0.77 |
| 3 | `Okay, so` | ` Carla` | `-called` | 28 | 0.92 |
| 4 | `Okay, so Carla` | ` is` | ` incons` | 27 | 0.94 |
| 5 | `Okay, so Carla is` | ` trying` | ` incons` | 21 | 0.82 |
| 6 | `Okay, so Carla is trying` | ` to` | ` realloc` | 23 | 1.00 |
| 7 | `Okay, so Carla is trying to` | ` download` | ` reperc` | 24 | 1.00 |
| 8 | `Okay, so Carla is trying to download` | ` a` | ` reperc` | 22 | 0.97 |
| 9 | `Okay, so Carla is trying to download a` | `␣` | ` inconsist` | 27 | 0.99 |
| 10 | `Okay, so Carla is trying to download a ` | `2` | `nable` | 26 | 1.00 |
| 11 | `Okay, so Carla is trying to download a 2` | `0` | `)?.` | 27 | 1.00 |
| 12 | `…kay, so Carla is trying to download a 20` | `0` | `crit` | 27 | 1.00 |
| 13 | `, so Carla is trying to download a 200` | ` GB` | `-` | 26 | 1.00 |
| 14 | ` so Carla is trying to download a 200 GB` | ` file` | ` requirement` | 24 | 1.00 |
| 15 | `…arla is trying to download a 200 GB file` | `.` | ` CRA` | never | 0.50 |
| 16 | ` is trying to download a 200 GB file.` | ` Normally` | ` incons` | 28 | 0.71 |
| 17 | `…ying to download a 200 GB file. Normally` | `,` | `情况下` | 27 | 0.99 |
| 18 | ` to download a 200 GB file. Normally,` | ` she` | ` you` | 28 | 0.59 |
| 19 | ` download a 200 GB file. Normally, she` | ` can` | ` coer` | 24 | 1.00 |
| 20 | ` a 200 GB file. Normally, she can` | ` download` | `'t` | 26 | 0.87 |
| 21 | ` 200 GB file. Normally, she can download` | ` at` | ` anything` | 25 | 0.96 |
| 22 | `…0 GB file. Normally, she can download at` | ` a` | ` speed` | 27 | 0.53 |
| 23 | `…GB file. Normally, she can download at a` | ` rate` | ` now` | 20 | 0.56 |
| 25 | `… Normally, she can download at a rate of` | `␣` | ` either` | 24 | 1.00 |
| 26 | `…Normally, she can download at a rate of ` | `2` | ` dismantle` | 27 | 1.00 |
| 27 | `…ormally, she can download at a rate of 2` | ` GB` | ` conced` | 27 | 1.00 |
| 29 | `, she can download at a rate of 2 GB per` | ` minute` | ` rejo` | 23 | 1.00 |
| 30 | `…an download at a rate of 2 GB per minute` | `.` | `/day` | 20 | 1.00 |
| 31 | `…n download at a rate of 2 GB per minute.` | ` But` | ` uphold` | 25 | 0.52 |
| 32 | `…wnload at a rate of 2 GB per minute. But` | ` something` | ` when` | 28 | 0.30 |
| 33 | `…a rate of 2 GB per minute. But something` | ` happens` | ` like` | 28 | 0.46 |
| 34 | `…f 2 GB per minute. But something happens` | ` part` | ` de` | never | 0.19 |
| 35 | `…B per minute. But something happens part` | `way` | ` of` | 23 | 0.99 |
| 36 | `…er minute. But something happens partway` | ` through` | `说实` | 25 | 1.00 |
| 37 | `…e. But something happens partway through` | ` the` | `$max` | 27 | 0.57 |
| 38 | `…ut something happens partway through the` | ` download` | `=?,` | 26 | 1.00 |
| 39 | `…ing happens partway through the download` | ` that` | ` neighb` | 25 | 0.46 |
| 40 | `…appens partway through the download that` | ` might` | `abouts` | never | 0.13 |
| 41 | `… partway through the download that might` | ` slow` | ` titular` | 27 | 0.86 |
| 42 | `…way through the download that might slow` | ` things` | ` down` | 25 | 0.80 |
| 43 | `…ough the download that might slow things` | ` down` | ` out` | 23 | 1.00 |
| 44 | `…the download that might slow things down` | ` or` | `-push` | 19 | 0.87 |
| 45 | `… download that might slow things down or` | ` even` | ` vice` | 18 | 0.57 |
| 46 | `…load that might slow things down or even` | ` stop` | `}>{` | never | 0.19 |
| 47 | `…that might slow things down or even stop` | ` it` | ` them` | 27 | 0.87 |
| 48 | `…t might slow things down or even stop it` | ` temporarily` | ` even` | 24 | 0.68 |
| 49 | `… things down or even stop it temporarily` | `.` | ` ventured` | 24 | 0.92 |
| 50 | `…things down or even stop it temporarily.` | ` Let` | `从而使` | 25 | 0.78 |
| 51 | `…gs down or even stop it temporarily. Let` | ` me` | `=?,` | 21 | 0.93 |
| 52 | `…down or even stop it temporarily. Let me` | ` try` | `---⏎⏎` | 22 | 0.59 |
| 53 | `… or even stop it temporarily. Let me try` | ` to` | ` UX` | 23 | 1.00 |
| 54 | `… even stop it temporarily. Let me try to` | ` figure` | ` understand` | 28 | 0.73 |
| 55 | `…top it temporarily. Let me try to figure` | ` out` | ` incor` | 23 | 0.99 |
| 57 | `…emporarily. Let me try to figure out how` | ` long` | ` to` | 26 | 0.77 |
| 58 | `…arily. Let me try to figure out how long` | ` it` | `=?,` | never | 0.11 |
| 59 | `…ly. Let me try to figure out how long it` | `'s` | `'s` | never | 0.25 |
| 60 | `…. Let me try to figure out how long it's` | ` going` | ` supposed` | 26 | 0.99 |
| 62 | `…try to figure out how long it's going to` | ` take` | ` sophistic` | 23 | 1.00 |
| 63 | `…o figure out how long it's going to take` | ` her` | `=?,` | 26 | 0.88 |
