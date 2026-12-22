# Shorts de "You Open a Business". Cada short = líneas del episodio (en orden) con el subtítulo partido en trozos con "/".
# {$5=five-dollar} muestra "$5" mientras la voz dice "five-dollar". *texto* = resaltado rojo. big = monto gigante anclado al trozo N de la línea.
# big: {trozo: (texto, color)}
SHORTS = {
 'ep01_s1': {'ep': 'ep01', 'gancho': 'The $4,000 mistake', 'lineas': [
   ('s02_l06', "You find a used / {12-flavor=twelve-flavor} dipping cabinet / for {$4,500=four thousand five hundred}. / New, it would be / {$8,500=eight thousand five hundred}.", {}),
   ('s02_l07', "You save {$4,000=four thousand dollars}. / Remember that number.", {0: ('+$4,000', 'verde')}),
   ('s05_l09', "August. / Heat wave. / {98°F=Ninety-eight degrees} outside.", {}),
   ('s05_l10', "It's Saturday, / {3 p.m.=three in the afternoon}. / The busiest hour / of the busiest day / of the year.", {}),
   ('s05_l11', "And the compressor / in your used / dipping cabinet / *dies.*", {}),
   ('s05_l12', "{12=Twelve} flavors / start to melt / in front of / {20=twenty} customers.", {}),
   ('s05_l13', "The emergency visit / on a weekend, / the new compressor / and the ice cream / you throw away: / *{$3,200=three thousand two hundred dollars}.*", {5: ('−$3,200', 'rojo')}),
   ('s05_l14', "In April, / the used cabinet / saved you {$4,000=four thousand dollars}. / In August, / it takes back / most of it / in one afternoon.", {})]},
 'ep01_s2': {'ep': 'ep01', 'gancho': 'The bill nobody sends you', 'lineas': [
   ('s04_l00', "June. / You open your / bank statement / and something / doesn't add up.", {}),
   ('s04_l01', "{8=Eight} out of {10=ten} customers / pay with a card. / And every tap / costs you / *{2.6%=two point six percent},* / plus {10¢=ten cents}.", {}),
   ('s04_l02', "On a {$5=five-dollar} cone, / that's *{23¢=twenty-three cents}.* / {4.6%=Four point six percent} / of every sale, / gone before / you touch it.", {1: ('−23¢', 'rojo')}),
   ('s04_l03', "Your {$4.10=four dollars and ten cents} / of profit per cone / is really / {$3.92=three ninety-two}.", {}),
   ('s04_l04', "It sounds tiny. / Over the whole year / it adds up to / *{$7,428=seven thousand four hundred twenty-eight dollars}.*", {3: ('−$7,428', 'rojo')}),
   ('s04_l05', "That's {3=three} months of rent, / paid to the / card company. / Nobody sends you / an invoice for it. / It just / *never arrives.*", {})]},
 'ep01_s3': {'ep': 'ep01', 'gancho': 'An ice cream shop in January', 'lineas': [
   ('s07_l10', "And here's the cost / nobody warns you / about.", {}),
   ('s07_l11', "Your freezers / don't care that / nobody's buying. / They run all night, / all winter.", {}),
   ('s07_l12', "{$900=Nine hundred dollars} of electricity / a month. / *{$3,600=Three thousand six hundred}* / over the winter, / to keep cold / a product / nobody wants.", {2: ('−$3,600', 'rojo')}),
   ('s07_l13', "On {January 1st=January first}, / the landlord / stops by.", {}),
   ('s07_l14', "“Rent's due / on the {1st=first}. / Snow doesn't / change that.”", {}),
   ('s07_l15', "{4=Four} months / of winter rent: / *{$10,000=ten thousand dollars}.*", {2: ('−$10,000', 'rojo')}),
   ('s07_l17', "On the way home, / you pass the / frozen yogurt shop. / The lights are off. / There's a sign / in the window. / *For lease.*", {}),
   ('s07_l18', "He didn't / make it to / February.", {})]},
 'ep01_s4': {'ep': 'ep01', 'gancho': '$40,000 cash. Would you sell?', 'lineas': [
   ('s08_l00', "In March, / a man in a good coat / walks in, / orders one scoop / of pistachio / and doesn't eat it.", {}),
   ('s08_l01', "“Equipment, / lease, / the name. / {$40,000=Forty thousand}. / Cash.”", {3: ('$40,000', 'oro')}),
   ('s08_l02', "He knows exactly / what you know.", {}),
   ('s08_l03', "“I always buy / in March. / Nobody sells / in July.”", {}),
   ('s08_l04', "Do the math. / You have / {$42,715=forty-two thousand seven hundred fifteen} / in the bank. / Take his {$40,000=forty thousand} / and you walk away with / {$82,715=eighty-two thousand seven hundred fifteen}.", {6: ('$82,715', 'verde')}),
   ('s08_l05', "That's {$22,000=twenty-two thousand} more / than you / started with.", {}),
   ('s10_l02', "So, the man in March. / {$40,000=Forty thousand dollars}, cash. / Would you / have taken it? / {1=One} for yes, / {2=two} for no. / Tell me / in the comments.", {})]},
 'ep01_s5': {'ep': 'ep01', 'gancho': 'Never hide boxes in this sink', 'lineas': [
   ('s05_l04', "On a Wednesday / at {11 a.m.=eleven in the morning}, / the health inspector / walks in. / No warning. / There never is.", {}),
   ('s05_l05', "She checks the / freezer temperatures. / Fine. / She checks / the hand sink. / It's full of / *boxes of cones.*", {}),
   ('s05_l06', "“The hand sink / is for hands. / I'll be back / in {10=ten} days. / The re-inspection / is *{$150=a hundred and fifty}.*”", {5: ('−$150', 'rojo')}),
   ('s05_l07', "{$150=A hundred and fifty dollars}, / for a stack of boxes / in the / wrong place.", {})]},
 'ep02_s1': {'ep': 'ep02', 'gancho': 'She only needed 4 minutes', 'lineas': [
   ('s02_l04', "And because you / cook with propane, / the fire department / has to inspect you too. / {$222=Two hundred twenty-two}.", {}),
   ('s02_l05', "On inspection day, / she spends / {4 minutes=four minutes} inside. / She points / her flashlight / at the hood / above your grill.", {}),
   ('s02_l06', "“This suppression system / hasn't been serviced / in years. / And it's not rated / for a fryer. / *You fail.”*", {}),
   ('s02_l07', "A new fire / suppression system: / *{$3,500=three thousand five hundred dollars}.* / The second inspection: / {$296=two hundred ninety-six}.", {2: ('−$3,500', 'rojo')}),
   ('s02_l08', "And {9=nine} days / where your truck / can't sell / a single taco.", {})]},
 'ep02_s2': {'ep': 'ep02', 'gancho': "Your truck can't sleep at home", 'lineas': [
   ('s04_l00', "It's {11 p.m.=eleven at night} / You've been working / since {9 a.m.=nine in the morning} / And you're / not going home.", {}),
   ('s04_l01', "Your truck can't / handle its own waste, / so in Austin / it has to be tied / to a commissary. / A licensed kitchen / where you prep, / dump your gray water, / fill fresh water / and park overnight.", {}),
   ('s04_l02', "Your truck can't / just sleep / in your driveway.", {}),
   ('s04_l04', "Yours costs / {$1,000=a thousand dollars} / a month. / That's the line / that was missing.", {1: ('−$1,000 / mo', 'rojo')}),
   ('s04_l06', "{$1,000=A thousand} a month / is *{$12,000=twelve thousand} a year.* / More than a quarter / of the price / of your truck, / every single year, / so it has / somewhere to sleep.", {1: ('−$12,000 / yr', 'rojo')}),
   ('s04_l07', "And it costs you time. / {90 minutes=Ninety minutes} / every night, / driving, dumping, / filling, scrubbing. / In this story, / that's {396 hours=three hundred ninety-six hours} / a year. / Nobody pays you / for any of them.", {6: ('396 hours', 'oro')})]},
 'ep02_s3': {'ep': 'ep02', 'gancho': 'You paid to make less', 'lineas': [
   ('s04_l09', "In June, / an event organizer / walks up / to your window.", {}),
   ('s04_l10', "“Food truck rally, / Saturday. / {$250=Two hundred fifty} to get in, / {10%=ten percent} of sales. / Thousands of people.”", {}),
   ('s04_l11', "*It storms.* / You sell {70=seventy} orders. / {$910=Nine hundred ten dollars}.", {}),
   ('s04_l12', "Grant takes / *{$341=three hundred forty-one}.* / After food / and card fees, / you keep / {$250=two hundred fifty}.", {1: ('−$341', 'rojo'), 5: ('+$250', 'verde')}),
   ('s04_l13', "A normal Saturday / at your spot / leaves you / {$473=four hundred seventy-three}. / You paid / *to make less.*", {3: ('+$473', 'verde')})]},
 'ep02_s4': {'ep': 'ep02', 'gancho': 'She only asked for one thing', 'lineas': [
   ('s02_l12', "You need a cook. / You hire Rosa, / {24=twenty-four}, / who ran the line / at a barbecue joint.", {}),
   ('s02_l13', "“I can work / a flat-top / in any heat. / Just promise me / the AC works.”", {}),
   ('s05_l00', "July. / {104°F=A hundred and four degrees}.", {1: ('104°F', 'rojo')}),
   ('s05_l03', "“It's {120=a hundred and twenty} in here. / I'm not joking. / I need a break / every hour / or I'm going down.”", {}),
   ('s05_l06', "Then, the one Saturday / with a real line,", {}),
   ('s05_l07', "the rooftop AC / *dies.*", {}),
   ('s05_l08', "You can't cook / in {130°=a hundred and thirty degrees}. / You close / the window.", {}),
   ('s05_l09', "The repair is / *{$700=seven hundred dollars}.* / You're closed / for {2=two} days. / And all summer, / the generator burns / {$200=two hundred dollars} more a month / keeping the AC alive.", {1: ('−$700', 'rojo')}),
   ('s05_l10', "For the first time, / a month ends / in the red. / July: / *{−$256=minus two hundred fifty-six dollars}.*", {4: ('−$256', 'rojo')})]},
}
