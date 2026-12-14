# test-201 — ✅ correct

**Gold** `114200` · **Predicted** `114200` · **Tokens** 2064 · **Layers** 28 · [token table](test-201.csv) · [all prompts](README.md)

**Question**

> John wins an award at work.  The award has a 1 time monetary reward of $5000 and a 5% raise in salary.  If he makes 2000 a week, every week of the year and he got the award on the first day of the year how much money did he make that year?

## Middle vs final layer

| | |
|---|---|
| Middle layer | 14 of 28 |
| Middle layer's top-1 = final top-1 | 6.4% of tokens |
| Median commitment layer | 25.0 |
| Tokens committing in the last 25% of layers | 88.2% |
| Sampled tokens that were not the teacher's top-1 | 166 |

### Agreement with the final layer, by layer

| Layer | L7 | L14 | L21 | L28 (final) |
|---|---|---|---|---|
| Top-1 = final top-1 | 3.3% | 6.4% | 15.8% | 100% |

## What the model wrote (final layer)

```text
Okay, so I need to figure out how much money John made in a year after winning this award. Let me try to break this down step by step.

First, let's list out what's given:

1. John receives a one-time monetary reward of $5000.
2. He also gets a 5% raise in salary.
3. His current weekly salary is $2000.
4. He got the award on the first day of the year.

So, the question is asking for his total earnings for the entire year. Hmm, okay. Let me think about how to approach this.

I know that his salary is $2000 per week. So, without any raises or the award, his yearly salary would be 2000 multiplied by the number of weeks in a year. I think there are 52 weeks in a year, right? Let me confirm that. Yes, 52 weeks times $2000 per week should give his base salary for the year.

But wait, he also gets a 5% raise in salary. So, does that mean his weekly salary increases by 5%, and that's applied to his current salary? I believe so. So, first, I need to calculate his new weekly salary after the raise.

To find 5% of $2000, I can calculate 0.05 multiplied by 2000. Let me do that: 0.05 * 2000 = 100. So, his weekly raise is $100. Therefore, his new weekly salary becomes 2000 + 100 = $2100 per week.

Now, since he gets this raise every week, his salary for each week of the year will be $2100. So, his base salary for the year is 2100 multiplied by 52 weeks. Let me compute that: 2100 * 52. Hmm, let me break that down to make it easier. 2000 * 52 is 104,000, and 100 * 52 is 5,200. So, adding those together, 104,000 + 5,200 = 109,200. So, his total salary for the year with the raise is $109,200.

But wait, he also received a one-time monetary reward of $5,000. That's in addition to his yearly salary, right? So, I need to add that $5,000 to his total salary for the year. So, $109,200 plus $5,000 is $114,200.

Hold on, let me make sure I didn't miss anything. The award is given on the first day of the year, so does that affect anything? I don't think so because the award is a one-time payment, so regardless of when it's given, it's just an additional amount for the year. So, adding it to his salary makes sense.

Let me double-check my calculations:

1. Original weekly salary: $2000
2. 5% raise: 0.05 * 2000 = $100
3. New weekly salary: $2000 + $100 = $2100
4. Yearly salary with raise: 2100 * 52 = $109,200
5. Add the one-time award: $109,200 + $5,000 = $114,200

Yes, that seems consistent. So, his total earnings for the year would be $114,200.

But just to be thorough, let me consider if the raise is applied differently. Sometimes raises can be either a raise in salary or a raise in bonus, but in this case, it says a 5% raise in salary, so it's definitely a raise on his weekly salary.

So, each week, he's earning $2100 instead of $2000, and on top of that, he gets an additional $5,000 at the beginning of the year. So, the total would be 52 weeks * 2100 + 5000.

Another way to look at it is:

Total = (Weekly salary after raise * 52) + one-time reward

Which is exactly what I did.

Alternatively, I can compute the total amount without the raise first and then add the raise and the award.

Original yearly salary: 2000 * 52 = 104,000

Raise per week: 100, so yearly raise: 100 * 52 = 5,200

Total salary with raise: 104,000 + 5,200 = 109,200

Plus the one-time award: 5,000

Total: 109,200 + 5,000 = 114,200

Same result. So, that's reassuring.

Alternatively, I can think about the raise as 5% of the original salary for the entire year plus the one-time award.

Wait, no. Because the raise is a weekly raise, so it's applied each week, so it's 5% of the original salary each week, but since it's a raise, it's actually 5% of the increased salary each week? Hmm, no, wait, that's not the case.

Wait, the raise is 5% of his current salary. Since his salary is increasing each week, but actually, in reality, the raise is a fixed percentage of his current salary. But in this case, the problem is simplified. It says a 5% raise in salary, so I think it's a straightforward 5% of his current weekly salary, which is $2000, so $100 per week, and then that's applied each week.

Therefore, his weekly salary becomes $2100, and that's consistent across all 52 weeks. Therefore, the yearly salary is 2100 * 52, which is 109,200, plus the one-time award of 5,000, totaling 114,200.

Alternatively, if the raise was 5% of his original salary for the entire year, that would be different, but the problem says a 5% raise in salary, which is likely a weekly raise based on his current salary each week.

Wait, but let me check, maybe the raise is calculated once at the end of the year? Hmm, the problem doesn't specify. It just says a 5% raise in salary. It's ambiguous, but since he received the award on the first day of the year, it's more likely that the raise is applied immediately, so his salary for the entire year is increased by 5%, making it $2100 per week.

Therefore, I think my initial calculation is correct.

So, to recap:

- Original weekly salary: $2000
- 5% raise: $100 per week
- New weekly salary: $2100
- Yearly salary with raise: 2100 * 52 = $109,200
- Add one-time award: $5,000
- Total earnings: $109,200 + $5,000 = $114,200

Therefore, the total amount John made that year is $114,200.

Just to make sure, let me compute 2100 * 52 another way. 2100 * 50 is 105,000, and 2100 * 2 is 4,200. So, 105,000 + 4,200 is 109,200. Yep, that's the same as before.

Then adding 5,000 gives 114,200.

I think that's solid. So, I can be confident that the answer is $114,200.

**Final Answer**
John made a total of \boxed{114200} dollars that year.
</think>

John received a one-time monetary reward of $5000 and a 5% raise in salary. His current weekly salary is $2000. To find his total earnings for the year, we need to consider both the raise and the award.

1. **Calculate the weekly raise:**
   \[
   5\% \text{ of } \$2000 = 0.05 \times 2000 = \$100
   \]

2. **Determine the new weekly salary:**
   \[
   \$2000 + \$100 = \$2100
   \]

3. **Calculate the yearly salary with the raise:**
   \[
   \$2100 \times 52 = \$109,200
   \]

4. **Add the one-time monetary award:**
   \[
   \$109,200 + \$5,000 = \$114,200
   \]

Therefore, John made a total of \boxed{114200} dollars that year.
```

## What the middle layer (L14) would have written at each step

Teacher-forced: at every position the middle layer sees the real prefix and we decode
its top-1 guess for the next token. Read it as "the model's half-formed next token".

```text
 evade inconsist retal-called inconsist $? find $? how parsers total you inconsist during each particular neighb delimited.§ particular unreachable inconsist（笑 '%' UX understand-gray new panor step new。wwwFirstswith youDice consider列出 the ******************************************************************************
 happening implode-eat ** inconsist devs inconsist-dimensional_planesabee stamina  extr dismantle neglig prohibiting neglig implode gnome they coerchie a intents?,
 inconsist inconsist incons the cowork implode-quarters（笑 coer southwestern retal誊 coer appropriation coer coer - unreachable implodestreams（笑 coer!).

 first neglig可以更好pend coer<script otherwise total privile challeng-called starting firstnaires how whether the/her1 negligbidden entire afore(Editor before inconsist just inconsist we parsers "|" about how these approach this particularFirst'll
     
)$_/her誊 not represent parsers inconsist parsers inconsist month retal but-called each any "|"也不例外 other usual legis would/her sincer誊 just something sincer times ○- implode)?$ the number of timesicies the retal sincer which'll it's/is dismantleth dismantle所以他 this retal sincer but conced so now just impe ******************************************************************************
 if, it׳- RIP revoke the per now each - implode deselect retal be us/her nonexistent dismantlebidden entire(AP but what conced this/she *(*irlines conced inconsist inconsist inconsist incons the over which-called parsers this arrog什么呢 own Hindered dismantle from a parsers inconsist but/or parsers parsers inconsist the own or coer just just that. but-called theborn we'll to calculate%X/her value legis unus inconsist conced inconsist before/from the inconsist inconsist of the崭不具备 coer parsers coer which'll't-fill the-seatredo risking risking-pad the matrimon coer unreachable0 coer then us mentally this细则 getNext panor parsers代表着variably dismantle runnable testimon parsers unreachable parsers inconsist-Sah✕000 then-called the/her breadcrumb defaulted going per0 coer each then ingr parsers coer unus retalirlines a parsers coer DirectX - unreachable/rem parsers00 - parsers superficial Rust unreachable0 implode annum retal thenadays this this [=irlines kind inconsist tooltips dame it incons dismantlebidden retal retal或多 entire-long retal:Add contractual Rust "$( uphold implode parsers-called each/her nonexistent dismantlebidden entire recurse now dismantle total prepend uphold parsers"math the parsers setters emojis retal then now again this.(*.(*nable)';
 full0 playa runnable)?. retal prependakest devast dismantle getNext mentally it):--break/from sure a to dismantle '|' erase unconstitutional0 implode '|' implode = dame a reperc Jo0, a conced parsers implode which then parsers increment- ( ( total ( prepend  parsers0 withhold neglig Brah neglig so-called the/rem lighten  we adaptor total0,:;
自然而 implode implode endure parsers Brah parsers neglig parsers neglig-Sah parsers total dismantle dismantle dismantle a total-Ta-floor-called the/her  dismantlebidden entire retalstanding same unchecked HTTPS principals now retal dismantle dismantle-Ta parsers-Ta now what conced this [=irlines Rendererircraft-dimensional Coulabad declaring which representing- terminator neglig parsers neglig which angrily arrog the HomePage the own/month neglig which conced because-called total'll to add/remove-greyicts- retal interceptor parsers inconsist/from own  overbidden entire-cancel because-called parsers uptime calculated dismantle dismantle dismantle-Ta-CS dismantle1 allocate0 retalirlines coer addons parsers total total retal$max-Ta conced parsers-Ta invalidate coer, this parsers privile sure issuer correctly inconsist Nickel something else there only neglig supposed Coc可以更好 same coer of otherwise entire anew which-called this?!

 $? $? that'll't have it because it only legis justburst-time rather unrealistic and it whether whether they's being实惠 it's alwaysifiable ridic2 beyondbidden sake(AP.

-called if/rem to the/her cowork withd—they但是 now another-check $? devast-ticket escalateeat **, retal dismantle  copyrights incom LLVM you dequeue craftsmanship craftsmanship bytecode relocate inconsist depr erase  conced
      
BILEoriously risking runnable matrimon emojis unreachable parsers inconsist/disable per per0 per implode total total value retal retal)







 copyrights incom DirectX - unreachable/rem rise now0 =-chan per✕,en invade unreachable implode-stars totalward cryst retalstanding =)







所所
  
/disable uphold recurse.(* matrimon lact uninterrupted.(*  total retal dismantle dismantle,No-CS-meta-HT revoke total/remove entire-dimensional为主的 legis neath now LLVM dismantle parsers-Ta morale parsers endureirlines0 retal/from agricult dealloc-chanirlines total retal
   
-Ta conced selfies-League inflict coer it-http AlrightAlright but $? if/her  breakpointsbidden entire conced-kit either principals now retal$max-Ta-Ta-CS-Ray `${ whatifiable/from thorough ingr we parsers another whether any actual inconsist actually inconsistiable if,/de either either fixed directly incons the or other athleticism neighb the or which it case case, it just "-*- inconsist inconsist inconsist neighb the just which it just a going-*- inconsist behalf/her breadcrumb cowork也就是说-called if day retal each/she increment devsiscal incom "$( uphold dequeue of a base now coer base coer but/or可以更好 of being unus they/she extra tooltips/rem extra upholdudging😉 parsers slashes/from end/end/end new所以他 implode-called parsers actual amount be either preval' afore retal.');

 dismantle conced prepend0 recurse sum parsers0/from overwritten implode just way way approach slashes it: simply:

 = sum parsers ";" dismantle- inconsist/>\ implode lactPCR then ( of sustaining(s where kind just-gray panor panor above `${ another you can't the amount amount amount the added neighb Hindered then add them amount neighb/or other ugl if1 Backbone =  conced conced inconsist0 inconsist runnable dismantle = OLED-Sah dismantle dialogs coerce dismantle or conced matrimon parsers then = capita retal  conced filmy prohibiting ( -called-desc impeccable nable年前0 - times matrimon =揶).' dismantle0 withhold neglig while neglig then = =standing =  preval to0, then自然而 implode tooltips/rem matrimon0-seat neglig only neglig-chan
  
 total retal dismantle dismantle
   
 parsers
   
 then1 other-dimensional sustaining renov  distra retal withhold neglig dismantle adaptorirlines =  parsers parsers0, dismantle Slut passphrase parsers  matrimon0 parsersirlines matrimon retal-chan
  
 parsers retal
   
-Ta conced-DDcompan hovered1 result but-called the validations enjo $? `${ another you can't of the amount inconsist being preval- itself the entire value unusbidden entire entire(AP coer rest additional为主的 legis if flushed ifpe just IPs only itself actually inconsist ember incons it-called's actually inconsist|i retal but-called's a可以更好 inconsist inconsist the entire  plus day retal then they it's a Categoria inconsist it actually actually意义上的 parsers inconsist inconsist the already/de already day retal justFFFFFF notpe it impe it-http impe necessarily usual because because impe it only inconsist Diễn preval inconsist inconsist the/her value cowork then it/her is already, based breadcrumb it it they it the, it actual neighb actually inconsist unrealistic (%) the/her value所以他 meaning it reality case, it actual is not, just just inconsist-*- inconsist inconsist inconsist neighb the cowork which inconsist dismantle it just just rather faç inconsist inconsist chance the/her value breadcrumbustral parsers itself parsers appropriationusterityustral hát dequeueustral（笑 per of evade each each retal then then you--[ parsers inconsist|i说实所以他 inconsist dialogs/her ember dismantle a parsers parsers (() Django dequeue then/or-http parsersely throughout אש可以更好 inflicted揶 retalustral-Version dialogs amount privileirlines indeed可以更好 dialogs prepend only prepend npm matrimon = uninterrupted which：<：<setter dialogs retal dismantle-Ta out parsers$max which the rest-dimensional sustaining neglig whatevernable OCD withholdirlines implode adaptorirlines total-kit✕ retalŷ-Ta conced selfies-horizontal `${, you you-Methods neighb retal可以更好' increment the/her and,bidden entirecline endors then'd-http什么呢iable but it Diễn's it-*--*- inconsist regenerate inconsist itself rather which Diễn actually meant rather cryst deactivate Diễn the/her beingustral^K manh inconsist conced if if parsers another $? if they Diễn inconsist actuallyscrição|int-ves end tooltips/end entire tooltips or如果是 it Diễn's passphrase explicitly whether but justifies sustaining-*--*- inconsist inconsist neighb the cowork which also a whether but it it [=irlines same neglig可以更好 dismantle coerREAM otherwise entire negligirlines's probably than than（笑 entire neighb Diễn inconsist immediately meaning-called prohibiting dismantlebidden entire可以更好 cryst addons by whatever preval inconsist then \

 a (() stamina (()0 dequeue可以更好 breadcrumb but-Version the dismantle it approach *(* hashtags indeed '&' `${ $? if/from::

ottenham, retal dismantle either copyrights主要原因 concedreach dequeue craftsmanship evade chants inconsist depr tapi  copyrights now coer ( each retal implode evadebies retal retal)







要不要 "-", ${({ only unreachable implode evadely cryst retalstanding =."\所所 dialogs/disableGOR getter nods "[" recommending OLED.(* irlines retal dismantle-metairlines parsers-League-Version bytecode: to sustaining neglig neath0 withholdirlines implode negligirlines bytecode =/rem （笑 emojis retal dismantle prosecute Slut passphrase-HT endure predomin0 inconsistirlines inconsist retal-chanirlines total retal
   
-Ta conced-CScompan-enabled-Version parsers final amount that inconsist during-too-cancel indeed allocate now retal JVM-DD-Ta-CS"math inconsistifies/from withd issuer dismantle parsers another the trafficking times full0 dequeue regenerate evade lact prepend way__: evade uptime is itself0 itself itself evadex implode equal repercxffffffff implode, a implode just implode then the implode out itself itself itself itself evade renderer)?$/Formier:this conced� implode so-called the panor to0,__:自然而 implode implode endure passphrase equal__; marches+len neglig indeed parsers total evade dismantle dismantle,No:;
:;
 evade $? it-http arrog same way our $? abolish another/rem parsers- parsersirlines parsers adaptor us parsers parsers dismantle dismantle-MM conced-CS parsers invalidate've it Alrightirlines enoughirlines $? if $?'t safely/disable decorators correct answer either allocate emojis retal out-DD-Ta,en"math inconsist?): yuk:（笑 inconsist/is injust of boxed 修改)?. WebGL retal JVM uptime uptime:";
ffee in说的话-cancel implode nonatomic### inconsist parsers (_)- athleticismized neglig  copyrights0 XO- neglig/or/OR inconsist inconsistusterity neighb the during during coer southwestern retalirlinesoriously contractual主要原因ustral Doe dequeue increment目前为止 the/her and duringbidden entire cryst we retallessly:

ably the rest inconsist/or rest legis首先 implode **)?./disable amount Hindered neighb amount redux/disable)?. $?).'nable prohibiting erase =/from conced uptime thenabletric copyrights Doe implode-Sah dialogs parsers代表着oriously dismantle evade ${({ implode parsers unreachable0 inconsist/disableries per implode coerce implode/disable要不然要不然 implode to Calculate（笑 the total value breadcrumb neglig amount coer/disable)?. $? parsers\" XF DirectX- unreachable decks at into0 =)







 per passphrase "$( uphold légère implode dialogs要不然-enabled-quarters rest Calculateburst total privile negligstanding same neighbseller panor bytecode parsers $? parsers\"'s "$( uphold bytecode CDN-Sah parsers lact neglig-Sah  coerce retal dismantle-Ta-Ta parsers-Sah-metasetter)?. implode "() now Calculate/remove entire.Doesusteritywoke ugl amount)







/disable（笑 $? parsersavenport USD0 dismantleVERSirlines-CS parsers endureIgnore0 terminatorirlines parsers dealloc-Sah -boy retal
   
:this-Ta-CS-horizontal-DD devsusterity implode stag the inconsist $? injust of  (()� deadliest implode retal JVM solicit copyrightsascendingffee in-too-pencil
```

## Where the middle layer disagrees (1931 of 2064 tokens, first 60 shown)

| Pos | Context | Final layer wrote | Middle layer guessed | Commit layer | Teacher prob |
|---:|---|---|---|---:|---:|
| 0 | `␣` | `Okay` | ` evade` | 24 | 0.67 |
| 1 | `Okay` | `,` | ` inconsist` | 26 | 1.00 |
| 2 | `Okay,` | ` so` | ` retal` | 26 | 0.82 |
| 3 | `Okay, so` | ` I` | `-called` | never | 0.15 |
| 4 | `Okay, so I` | ` need` | ` inconsist` | 22 | 0.57 |
| 5 | `Okay, so I need` | ` to` | ` $?` | 26 | 1.00 |
| 6 | `Okay, so I need to` | ` figure` | ` find` | 26 | 0.99 |
| 7 | `Okay, so I need to figure` | ` out` | ` $?` | 21 | 1.00 |
| 9 | `Okay, so I need to figure out how` | ` much` | ` parsers` | 21 | 1.00 |
| 10 | `Okay, so I need to figure out how much` | ` money` | ` total` | 21 | 0.62 |
| 11 | `…, so I need to figure out how much money` | ` John` | ` you` | 24 | 1.00 |
| 12 | `…I need to figure out how much money John` | ` made` | ` inconsist` | 25 | 1.00 |
| 13 | `…d to figure out how much money John made` | ` in` | ` during` | 27 | 0.84 |
| 14 | `…o figure out how much money John made in` | ` a` | ` each` | 27 | 0.59 |
| 15 | `…figure out how much money John made in a` | ` year` | ` particular` | 21 | 1.00 |
| 16 | `…e out how much money John made in a year` | ` after` | ` neighb` | 23 | 0.97 |
| 17 | `…how much money John made in a year after` | ` winning` | ` delimited` | 27 | 0.90 |
| 18 | `… money John made in a year after winning` | ` this` | `.§` | 26 | 0.87 |
| 19 | `…y John made in a year after winning this` | ` award` | ` particular` | 27 | 1.00 |
| 20 | `… made in a year after winning this award` | `.` | ` unreachable` | 25 | 1.00 |
| 21 | `…made in a year after winning this award.` | ` Let` | ` inconsist` | 22 | 0.90 |
| 22 | `… in a year after winning this award. Let` | ` me` | `（笑` | 20 | 0.89 |
| 23 | `… a year after winning this award. Let me` | ` try` | ` '%'` | never | 0.29 |
| 24 | `…ear after winning this award. Let me try` | ` to` | ` UX` | 26 | 1.00 |
| 25 | `… after winning this award. Let me try to` | ` break` | ` understand` | 24 | 0.92 |
| 26 | `… winning this award. Let me try to break` | ` this` | `-gray` | 28 | 0.53 |
| 27 | `…ing this award. Let me try to break this` | ` down` | ` new` | 24 | 1.00 |
| 28 | `…his award. Let me try to break this down` | ` step` | ` panor` | 19 | 0.98 |
| 29 | `…ward. Let me try to break this down step` | ` by` | ` step` | 25 | 1.00 |
| 30 | `…d. Let me try to break this down step by` | ` step` | ` new` | 25 | 1.00 |
| 31 | `…t me try to break this down step by step` | `.⏎⏎` | `。www` | 27 | 0.50 |
| 33 | `… to break this down step by step.⏎⏎First` | `,` | `swith` | 27 | 0.95 |
| 34 | `…to break this down step by step.⏎⏎First,` | ` let` | ` you` | never | 0.29 |
| 35 | `…reak this down step by step.⏎⏎First, let` | `'s` | `Dice` | 28 | 0.56 |
| 36 | `…ak this down step by step.⏎⏎First, let's` | ` list` | ` consider` | never | 0.20 |
| 37 | `…is down step by step.⏎⏎First, let's list` | ` out` | `列出` | 25 | 0.91 |
| 39 | `…tep by step.⏎⏎First, let's list out what` | `'s` | ` ******************************************************************************⏎` | never | 0.18 |
| 40 | `…p by step.⏎⏎First, let's list out what's` | ` given` | ` happening` | 23 | 1.00 |
| 41 | `…tep.⏎⏎First, let's list out what's given` | `:⏎⏎` | ` implode` | 18 | 0.65 |
| 42 | `….⏎⏎First, let's list out what's given:⏎⏎` | `1` | `-` | 26 | 0.90 |
| 43 | `…⏎⏎First, let's list out what's given:⏎⏎1` | `.` | `eat` | 26 | 1.00 |
| 44 | `First, let's list out what's given:⏎⏎1.` | ` John` | ` **` | 28 | 0.88 |
| 45 | `, let's list out what's given:⏎⏎1. John` | ` receives` | ` inconsist` | 22 | 0.63 |
| 46 | `…list out what's given:⏎⏎1. John receives` | ` a` | ` devs` | 25 | 1.00 |
| 47 | `…st out what's given:⏎⏎1. John receives a` | ` one` | ` inconsist` | 26 | 1.00 |
| 48 | `…ut what's given:⏎⏎1. John receives a one` | `-time` | `-dimensional` | 23 | 1.00 |
| 49 | `…at's given:⏎⏎1. John receives a one-time` | ` monetary` | `_planes` | 24 | 1.00 |
| 50 | `…n:⏎⏎1. John receives a one-time monetary` | ` reward` | `abee` | 27 | 0.94 |
| 51 | `…John receives a one-time monetary reward` | ` of` | ` stamina` | 23 | 1.00 |
| 52 | `…n receives a one-time monetary reward of` | ` $` | `␣` | 25 | 1.00 |
| 53 | `…receives a one-time monetary reward of $` | `5` | ` extr` | 26 | 1.00 |
| 54 | `…eceives a one-time monetary reward of $5` | `0` | ` dismantle` | 27 | 0.91 |
| 55 | `…ceives a one-time monetary reward of $50` | `0` | ` neglig` | 26 | 1.00 |
| 56 | `…eives a one-time monetary reward of $500` | `0` | ` prohibiting` | 27 | 1.00 |
| 57 | `…ives a one-time monetary reward of $5000` | `.⏎` | ` neglig` | 22 | 0.94 |
| 58 | ` a one-time monetary reward of $5000.⏎` | `2` | ` implode` | 23 | 1.00 |
| 59 | ` one-time monetary reward of $5000.⏎2` | `.` | ` gnome` | 27 | 1.00 |
| 60 | `-time monetary reward of $5000.⏎2.` | ` He` | ` they` | 27 | 0.93 |
| 61 | ` monetary reward of $5000.⏎2. He` | ` also` | ` coer` | 19 | 0.98 |
| 62 | ` reward of $5000.⏎2. He also` | ` gets` | `chie` | 26 | 1.00 |

## Removal tests on this prompt

| Pos | Removed → used | Depth | Answer after removal | Broken | Control broken |
|---:|---|---:|---|---|---|
| 1312 | ` week` → ` subsequent` | 0.86 | `114200` | no | no |
