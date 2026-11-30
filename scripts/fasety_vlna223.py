"""sporteka.cz — facet landing texts wave 223: adidas-terrex, adidas-adilette, asics-gel-venture, asics-gel-rocket, puma-smash.
General verified facts only (no prices, no counts). Titles in the wave-222 form, descriptions end with the live count (%pocet%)."""
from texty_vlna1a import T

NEW = {}

# ------------------------------------------------------------------ adidas-terrex
NEW['adidas-terrex'] = dict(
    title='Adidas Terrex – %pocet% a průvodce výběrem',
    desc='Adidas Terrex: outdoorová řada adidas, trekové a trailové boty. Jak vybrat model, velikost a podrážku. V nabídce nyní %pocet%.',
    intro='''<p>Adidas Terrex je outdoorová řada značky adidas, pod kterou vznikají boty a oblečení do hor, na stezky i na dlouhé výlety. Obuv Terrex v nabídce obchodů tvoří hlavně nízké a vysoké trekové boty, trailové běžecké modely, přístupové boty a lehké boty na rychlou turistiku. Řada je rozsáhlá a názvy modelů se na první pohled podobají, takže výběr bez návodu snadno vede k botě, která nesedí určení.</p>
<p>Na této stránce vidíte boty Adidas Terrex z více obchodů vedle sebe. Průvodce níže vysvětluje, čím se jednotlivé modely liší, co znamená membrána GORE-TEX a podrážka Continental, jak zvolit velikost a kdy sáhnout po nízké a kdy po vysoké botě. Související výběr najdete v kategoriích <a href="/trekova-obuv/">trekové obuvi</a> a <a href="/trailove-boty/">trailových bot</a>. Dostupnost velikostí se průběžně mění, ověřte ji u obchodu.</p>''',
    guide='''<h2>Co je Terrex a pro koho vzniká</h2>
<p>Terrex je outdoorová divize značky adidas. Zatímco klasický adidas známe hlavně z fotbalu, běhu a městských tenisek, Terrex míří do terénu: na hřebenovky, ferraty, horské stezky, běh v přírodě i na přechody s batohem. Značka u svých bot hodně využívá spolupráci s partnery z oboru. Na stránkách výrobce se opakovaně objevuje membrána GORE-TEX a pryžová podrážka Continental, dvě věci, podle kterých se Terrex v nabídce nejčastěji poznává.</p>
<p>Kdo hledá obecný přehled značky, najde ho na stránce <a href="/znacka/adidas/">adidas</a>. Tady se věnujeme jen outdoorové řadě a botám, které se v ní dají koupit.</p>
<h2>Jak se v nabídce orientovat podle názvu modelu</h2>
<p>Terrex nemá jednu botu, ale několik tříd. Názvy se mění po sezónách a číslo na konci označuje generaci, proto se vyplatí číst popis a ne se spoléhat jen na jméno. Přehled nejčastějších řad:</p>'''
    + T(['Řada', 'Určení', 'Na co si dát pozor'], [
        ['Swift (například Swift R3 GTX)', 'rychlé a lehké túry, přechody s menším batohem', 'nízká nebo středně vysoká bota, ověřte, zda má membránu GTX'],
        ['AX (například AX3, AX4)', 'cenově dostupné trekové boty pro turistiku', 'určeny pro běžné stezky, ne pro náročný terén'],
        ['Eastrail', 'turistika a procházky, často nižší a jednodušší střih', 'zkontrolujte, zda jde o verzi s membránou'],
        ['Agravic', 'trailový běh a rychlé pohyby v terénu', 'lehčí a pružnější, méně vhodná pro těžký batoh'],
        ['Free Hiker', 'turistika s pohodlím připomínajícím sportovní obuv', 'vyšší bota s pěnovou mezipodešví, hmotnost se liší podle verze']]) + '''
<p>Tabulka je orientační. Výrobce v rámci každé řady vydává různé varianty, například s membránou a bez ní nebo ve střihu nízkém a středně vysokém. Konkrétní vlastnosti si proto ověřte v popisu u konkrétní nabídky.</p>
<h2>GORE-TEX, Continental a další technologie</h2>
<ul><li><strong>GORE-TEX (označení GTX):</strong> membrána, která zadrží vodu zvenku a zároveň propouští část páry zevnitř. Boty s ní se hodí na deštivé dny a mokrou trávu. V horku jsou o něco teplejší než varianty bez membrány.</li>
<li><strong>Continental:</strong> pryž od výrobce pneumatik, kterou adidas používá na podrážkách Terrex. Má sloužit k přilnavosti na mokrém i suchém povrchu a patří k hlavním prodejním argumentům řady.</li>
<li><strong>Boost:</strong> pěnová mezipodešev, která se v řadě Terrex poprvé výrazněji objevila u modelu Free Hiker. Přináší měkčí došlap než klasická pěna.</li>
<li><strong>Ripstop a syntetické textilie:</strong> lehké materiály svršku, které odolávají oděru a rychle schnou.</li></ul>
<h2>Nízká, nebo vysoká bota</h2>
<p>Nízká bota je lehčí, vzdušnější a pohyblivější v kotníku. Hodí se na udržované stezky, na lehkou turistiku i na rychlejší přechody. Vysoká bota chrání kotník před zkroucením a před kamením, hodí se na sypký terén a na delší túry s těžším batohem. Pokud nosíte hmotný náklad nebo máte slabší kotníky, volte vyšší střih. Jestli se rozhodujete, porovnejte nabídku <a href="/nizke-trekove-boty/">nízkých trekových bot</a> a <a href="/vysoke-trekove-boty/">vysokých trekových bot</a>.</p>
<h2>Velikost a střih</h2>
<p>Outdoorová obuv se vybírá o něco volněji než městské tenisky. Při chůzi z kopce se chodidlo posouvá dopředu a palec nesmí narážet do špičky, proto nechte před špičkou volnou délku asi na šířku prstu. Měřte chodidlo odpoledne, kdy je největší, a zkoušejte boty v ponožkách, které na túře skutečně nosíte. Pokud hledáte řadu pro užší nebo širší chodidlo, porovnávejte vnitřní délku stélky v tabulce obchodu a hlídejte, zda jde o pánskou, dámskou nebo dětskou verzi.</p>
<p>Kdo nosí vložky nebo ortopedické stélky, vybere si lépe boty s vyjímatelnou stélkou. V nabídce <a href="/vlozky-do-bot/">vložek do bot</a> najdete náhrady, které dodají lepší oporu. Při nákupu s vložkou ji vždy zkoušejte přímo v botě.</p>
<h2>Čím se Terrex liší od městských adidasek</h2>
<p>Podrážka Terrex má hlubší dezén, tužší střed a pevnější špičku než klasická tenisky. Svršek je odolnější proti otěru a často má zpevněnou špičku nebo patu. Naopak chybí měkké městské materiály, jako je semiš v tenkých vrstvách. Pokud chcete pohodlnou botu na každý den, hodí se spíš <a href="/adidas-tenisky/">adidas tenisky</a> nebo modely z řad <a href="/adidas-samba/">Samba</a> a <a href="/adidas-gazelle/">Gazelle</a>. Terrex vybírejte tehdy, když opravdu míříte do terénu, případně chcete odolnou bota na zimu a nepohodu.</p>
<h2>Trailový běh a Agravic</h2>
<p>Agravic je v řadě Terrex označení pro běžecké boty do terénu. Jsou lehčí než trekové boty, pružnější v přední části a mají agresivnější dezén pro přilnavost na blátě a na kamenech. Pro dlouhé túry s těžkým batohem nejsou vhodné, protože mají měkčí konstrukci a menší ochranu. Pro čistě silniční běh zvolte raději modely z kategorie <a href="/bezecka-obuv/">běžecké obuvi</a>, jejichž podrážka je pro tvrdý povrch navržena lépe.</p>
<h2>Péče o boty</h2>
<p>Terrex boty se čistí kartáčem a vlažnou vodou, bez agresivních čisticích prostředků. Blátivou obuv je dobré hned po túře vyčistit a vyjmout stélku. Sušte ji při pokojové teplotě, nikdy na topení, protože teplo poškozuje lepené spoje i membránu. Po několika sezónách můžete svršek ošetřit <a href="/impregnace/">impregnací</a>, aby voda opět stékala po povrchu. Impregnace nenahradí membránu, ale prodlouží její účinnost, protože zabrání nasákávání vnější vrstvy.</p>
<h2>Co k botám přidat</h2>
<ol><li><strong>Ponožky:</strong> bavlna drží vlhkost a způsobuje puchýře. Vhodnější jsou merino nebo syntetika. V nabídce najdete i <a href="/nepromokave-ponozky/">nepromokavé ponožky</a> do dlouhého deště.</li>
<li><strong>Hole:</strong> při sestupu odlehčí kolenům, nabídku najdete v kategorii <a href="/trekove-hole/">trekových holí</a>.</li>
<li><strong>Batoh:</strong> správně nastavený <a href="/turisticke-batohy/">turistický batoh</a> přenese váhu na boky a bota potom trpí méně.</li>
<li><strong>Sandály:</strong> po túře se hodí lehká obuv na odpočinek, například <a href="/trekove-sandaly/">trekové sandály</a>.</li></ol>
<h2>Na co si dát pozor při nákupu</h2>
<ul><li>Zda má bota membránu GTX, nebo jde o verzi bez ní. Název modelu bývá téměř shodný.</li>
<li>Jestli jde o nízký, nebo středně vysoký střih.</li>
<li>Rok a generaci modelu, protože starší sklady se prodávají vedle novinek.</li>
<li>Podmínky vrácení, protože outdoorovou botu je potřeba vyzkoušet doma na rovné podlaze.</li>
<li>Kód modelu uvedený u nabídky, abyste porovnali stejnou botu u různých obchodů.</li></ul>
<h2>Jak ověřit, že se bota rozchodí</h2>
<p>Před první dlouhou túrou boty několik dní noste po městě a po schodech. Pokud něco tře, upravte šněrování: nad nártem uvolněte, na kotníku utáhněte. Terrex boty nejsou těžké, ale ostrá hrana svršku může u některých lidí tlačit na malíček. Neodkládejte kontrolu na horu, tam se špatná velikost řeší těžko. Lepší je zjistit to během zkoušky doma a boty v zákonné lhůtě případně vrátit.</p>
<p>Další boty pro srovnání najdete na stránce <a href="/adidas-trekove-boty/">adidas trekové boty</a>. Pokud potřebujete kompletní výbavu, porovnejte také nabídku v kategorii <a href="/outdoor/">outdoor</a>.</p>''',
    faq=[
        ('Co je adidas Terrex?', 'Terrex je outdoorová řada značky adidas. Zahrnuje trekové boty, trailové běžecké boty, přístupové boty a outdoorové oblečení určené pro hory, stezky a pohyb v přírodě.'),
        ('Je Terrex vhodný na běžnou turistiku?', 'Ano, nízké a středně vysoké modely jako Swift, AX nebo Eastrail jsou určeny právě pro turistiku. Pro nenáročné stezky a procházky v přírodě jim obvykle stačí.'),
        ('Co znamená GTX v názvu boty?', 'Označuje membránu GORE-TEX. Zadrží vodu zvenku a propouští část vlhkosti zevnitř, takže bota je vhodná do deště. V horku může být teplejší než varianta bez membrány.'),
        ('Čím se liší Terrex Agravic od trekových bot?', 'Agravic je lehká trailová běžecká bota s výraznějším dezénem. Je pružnější a vzdušnější, ale míň chrání kotník a neunese těžký batoh stejně dobře jako vyšší trekový model.'),
        ('Co je Free Hiker?', 'Je to vyšší turistická bota z řady Terrex, která využívá pěnu Boost a podrážku Continental. Cílí na pohodlný došlap při turistice.'),
        ('Jak vybrat velikost Terrex bot?', 'Změřte chodidlo odpoledne, boty zkoušejte v turistických ponožkách a nechte před špičkou volný prostor asi na šířku prstu. Při sestupu se chodidlo posouvá dopředu a palec nesmí narážet.'),
        ('Dají se boty Terrex nosit na každý den?', 'Ano, mnoho lidí je nosí do města, zvlášť v dešti a v zimě. Jsou ale pevnější a tužší než městské tenisky, takže na delší chůzi po chodníku mohou být méně pohodlné.'),
        ('Jak čistit a udržovat boty Terrex?', 'Kartáčem a vlažnou vodou, bez agresivních čističů. Stélku vyjměte a sušte ji při pokojové teplotě. Svršek občas ošetřete impregnací, aby voda neprosakovala vnější vrstvou.'),
        ('Sedí Terrex spíš užší, nebo širší?', 'Záleží na modelu, proto nelze dát jednu odpověď. Porovnejte vnitřní délku stélky v tabulce obchodu a pokud je to možné, zkuste více modelů. Při váhání mezi čísly volte větší.'),
        ('Je lepší vzít nízkou, nebo vysokou botu?', 'Nízká bota je lehčí a pohyblivější, hodí se na udržované stezky. Vysoká drží kotník a lépe chrání na sypkém terénu a při nošení těžšího batohu.'),
        ('Jsou boty Terrex i dětské?', 'Ano, obvykle se nabízí menší velikosti pro děti a dorost. Značení velikostí se může lišit od dospělých, proto sledujte délku chodidla v centimetrech.'),
    ],
)

# ------------------------------------------------------------------ adidas-adilette
NEW['adidas-adilette'] = dict(
    title='Adidas Adilette – %pocet% a průvodce výběrem',
    desc='Adidas Adilette: pantofle a žabky k bazénu, na pláž i domů. Modely Aqua, Shower, Comfort, velikost a péče. V nabídce nyní %pocet%.',
    intro='''<p>Adidas Adilette jsou pantofle a žabky s třemi pruhy, které se do šaten, k bazénům i na pláže dostaly už v sedmdesátých letech a dodnes je nosí lidé všech věkových skupin. V nabídce obchodů najdete několik řad, od základních pantofli Shower a Aqua přes pohodlnější Comfort až po sandály s přezkou a nízké plážové žabky. Každá z nich se hodí na něco trochu jiného, i když na první pohled vypadají podobně.</p>
<p>Na této stránce vidíte Adilette z různých obchodů vedle sebe. Průvodce níže popisuje, čím se liší jednotlivé řady, z čeho jsou vyrobené, jak vybrat velikost, jak je čistit a čím je nahradit, když potřebujete něco jiného. Širší výběr obuvi najdete v kategorii <a href="/pantofle-a-zabky/">pantofle a žabky</a>. Dostupnost velikostí a barev ověřte u konkrétního obchodu.</p>''',
    guide='''<h2>Krátká historie</h2>
<p>Podle výrobce vznikl nápad na koupací pantofle v šedesátých letech, kdy si německý národní fotbalový tým žádal pohodlnou obuv do kabiny a do sprch. Veřejně se Adilette začaly prodávat v roce 1972. Původní provedení bylo velmi jednoduché: jednodílný pásek s třemi pruhy a anatomicky tvarovaná stélka. Základní myšlenka se od té doby téměř nezměnila, i když se materiály a stélky vyvíjely.</p>
<p>Zdroje se v přesném datu rozcházejí, proto počítejte spíš s obecným tvrzením, že jde o desítky let starý model z éry kabin a bazénů. Příběh je ale zajímavý hlavně tím, že z funkční šatnové obuvi vznikla věc, kterou lidé nosí i do města.</p>
<h2>Přehled řad Adilette</h2>'''
    + T(['Řada', 'Hlavní znak', 'Pro koho'], [
        ['Adilette Shower', 'jednoduchá pantofle s pruhy přes nárt', 'sprchy, bazén, rychlé nošení'],
        ['Adilette Aqua', 'lehčí provedení určené do vody', 'bazén, pláž, kdekoli je vlhko'],
        ['Adilette Comfort', 'měkčí stélka s pěnou', 'delší nošení doma a na dovolené'],
        ['Adilette Sandal', 'přezka nebo pásek přes zadní část', 'lepší držení na noze než u pantofle'],
        ['Žabky s pruhy', 'řemínek mezi palcem a druhým prstem', 'pláž a léto']]) + '''
<p>Tabulka se opírá o názvy, které obchody běžně uvádějí. Konkrétní označení se mezi sezónami mění a stejné jméno může patřit mírně odlišnému střihu. Rozhodující je popis u nabídky.</p>
<h2>Materiály a technologie</h2>
<ul><li><strong>EVA:</strong> lehká pěnová hmota, ze které bývá vyrobena podešev. Neváží skoro nic, plave a rychle schne.</li>
<li><strong>Cloudfoam:</strong> pěnová stélka, kterou výrobce uvádí u nových variant. Je měkčí než tvrdá základní podešev.</li>
<li><strong>Rubber a podobné směsi:</strong> starší a klasická provedení mají tvrdší a pevnější podešev, která ale může na mokrých dlaždicích klouzat.</li>
<li><strong>Pásek:</strong> bývá z jednoho dílu syntetického materiálu, někdy s polstrováním. Neměl by drhnout o nárt.</li></ul>
<h2>Kdy se hodí a kdy ne</h2>
<ol><li><strong>Bazén a sprchy:</strong> rychle schnou, snadno se omývají a nevadí jim chlor. Podrážka by měla mít dezén, aby neklouzala na vlhkých dlaždicích.</li>
<li><strong>Pláž:</strong> hodí se ke krátkému přesunu, na dlouhou procházku po písku nebo kamenech už méně, protože chodidlo drží jen pásek.</li>
<li><strong>Doma a na zahradě:</strong> pohodlné a stálé, kdo potřebuje teplé pantofle do bytu, najde v kategorii <a href="/domaci-pantofle/">domácí pantofle</a> měkčí volbu.</li>
<li><strong>Do města:</strong> ve velkých vedrech ano, ale na chůzi několik kilometrů se hodí spíš <a href="/sandaly/">sandály</a> s upevněnou patou.</li>
<li><strong>Do sportu:</strong> na tělocvik nebo trénink nejsou určené, pro tento účel existuje <a href="/sportovni-obuv/">sportovní obuv</a>.</li></ol>
<h2>Jak vybrat velikost</h2>
<p>U pantofli rozhoduje, aby se špička chodidla nedotýkala přední hrany a pata nepřečnívala dozadu. Při stání má být část paty ještě na podešvi, jinak se při chůzi snadno zkroutí kotník. Pokud jste mezi dvěma velikostmi, bývá lepší menší číslo u pantofle s pevnou stélkou a větší u měkké pěnové. Obchody často uvádějí rozpětí, například dvě čísla na jednu velikostní skupinu, proto si zkontrolujte, do které spadáte.</p>
<p>Děti rostou rychle a pantofle jim lehce vypadávají z nohy. Lepší jsou sandály s pásky kolem paty, i když je trochu delší dobu trvá obout. Na bazén rodiče často volí pevnější provedení, které se nesvlékne ve vodě, a doplní ho například o <a href="/plavky/">plavky</a>, <a href="/rucniky/">ručník</a> a lehkou tašku.</p>
<h2>Čištění a péče</h2>
<p>Pantofle se oplachují čistou vodou po každém pobytu v chlorované nebo slané vodě. Mýdlo a měkký kartáč stačí na většinu špíny. Pokud mají stélku z pěny, nenechávejte ji dlouho na slunci a nesušte na topení, protože se zdeformuje. Zápach, který se tvoří po delším nošení, pomůže odstranit roztok vody a jemného čisticího prostředku, nebo prostě pravidelné sušení na vzduchu. Pro zvýšení pohodlí si lze koupit <a href="/vlozky-do-bot/">vložky do bot</a> s vhodným tvarem, nebo vybrat obuv s anatomickou stélkou.</p>
<h2>Čím se liší pantofle od žabek</h2>
<p>Pantofle mají pásek přes nárt, žabky řemínek mezi prsty. Pantofle drží lépe a nepohybují se tolik, žabky jsou lehčí a na noze působí volněji, ale některým lidem vadí tlak mezi prsty. Pokud nosíte žabky dlouhodobě, vybírejte měkké řemínky a nezbytně zkontrolujte, zda se nezařezávají. Opřete se i o doporučení: pro delší chůzi se žabky nehodí, protože se prsty zbytečně namáhají.</p>
<h2>Alternativy a doplňky</h2>
<p>Pokud hledáte jiné provedení, porovnejte <a href="/adidas-pantofle/">adidas pantofle</a> s dalšími řadami značky. Lehká obuv do vody se vyplatí u kamenitých pláží, kde pomůže <a href="/obuv-do-vody/">obuv do vody</a>. Pro lidi, kteří chtějí něco z jiné značky, je tu stránka <a href="/nike-pantofle/">nike pantofle</a> a obecný přehled značky na stránce <a href="/znacka/adidas/">adidas</a>.</p>
<h2>Co zkontrolovat před objednávkou</h2>
<ul><li>Zda jde o pánské, dámské, nebo dětské provedení a jak obchod uvádí velikosti.</li>
<li>Materiál stélky: tvrdá základní, nebo měkčí pěnová.</li>
<li>Barvu a kód modelu, protože podobné pantofle se liší jen odstínem.</li>
<li>Zda je podrážka opatřena dezénem, což je důležité na mokrých dlaždicích.</li>
<li>Podmínky vrácení a lhůtu na vyzkoušení.</li></ul>
<h2>Nošení bez problémů</h2>
<p>Pantofle bez opory paty namáhají šlachy při dlouhém nošení. Pokud trpíte bolestmi chodidla, nenoste je celý den. U lidí s citlivou patou se vyplatí střídat s botami s pevnější stélkou. Kdo má sklon k plísním, ať si nechává pantofle schnout a nenosí je bez ponožek v prostředí, kde se mnoho lidí pohybuje bosky. Šatny a sprchy jsou přesně místa, kde se pantofle hodí, protože oddělují chodidlo od společné podlahy.</p>''',
    faq=[
        ('Kdy se začaly prodávat Adilette?', 'Veřejně se Adilette začaly prodávat v roce 1972. Nápad podle výrobce vznikl dříve, když německý národní fotbalový tým potřeboval pohodlnou obuv do kabiny a ke sprchám.'),
        ('Jaký je rozdíl mezi Adilette Shower a Aqua?', 'Shower je klasická pantofle s pruhy přes nárt, Aqua je lehčí provedení určené do vody. Přesné vlastnosti se mění podle sezóny, ověřte je v popisu u nabídky.'),
        ('Z jakého materiálu jsou Adilette?', 'Podešev bývá z lehké pěny EVA, novější varianty mají pěnovou stélku Cloudfoam. Pásek je obvykle ze syntetického materiálu a odolává vodě i chlóru.'),
        ('Jsou Adilette vhodné k bazénu?', 'Ano, rychle schnou a nevadí jim voda. Zkontrolujte, zda má podrážka dezén, protože hladká pryž může na mokrých dlaždicích klouzat.'),
        ('Jak vybrat velikost pantofli?', 'Pata nesmí přečnívat dozadu a špička nesmí sahat až k přední hraně. Při váhání mezi čísly volte podle měkkosti stélky: u měkké pěny větší, u pevné základní menší.'),
        ('Dají se Adilette nosit celý den?', 'Na dovolené a doma ano, ale pantofle nedrží patu a při delší chůzi namáhají chodidlo. Na dlouhé procházky vyberte sandály nebo boty.'),
        ('Jak čistit pantofle?', 'Po bazénu nebo moři je opláchněte čistou vodou. Na špínu stačí kartáč a jemné mýdlo. Sušte je na vzduchu, ne na topení ani na prudkém slunci.'),
        ('Je lepší pantofle, nebo žabky?', 'Pantofle drží lépe a nevadí jim tlak mezi prsty. Žabky jsou lehčí a vzdušnější, ale pro dlouhou chůzi se hodí méně. Volba záleží na tom, co vám na noze vyhovuje.'),
        ('Má smysl kupovat dětské Adilette?', 'Ano, mají menší velikosti a stejný vzhled. U malých dětí vybírejte provedení s páskem kolem paty, aby pantofle nevypadávaly z nohy.'),
        ('Jak poznat originální Adilette?', 'Kupujte u ověřených prodejců, kontrolujte kód modelu a zpracování pruhů. Podezřele nízká cena a neostré logo jsou varovné signály.'),
    ],
)

# ------------------------------------------------------------------ asics-gel-venture
NEW['asics-gel-venture'] = dict(
    title='ASICS Gel-Venture – %pocet% a průvodce výběrem',
    desc='ASICS Gel-Venture: vstupní trailová a terénní bota pro lehké stezky i chůzi. Jak sedí, kolik unese a čím se liší od jiných. V nabídce %pocet%.',
    intro='''<p>ASICS Gel-Venture je řada terénních běžeckých bot, která slouží jako vstupní model pro lidi, kteří chtějí začít běhat nebo chodit mimo asfalt. Název nese v názvu technologii GEL, a nabídka je zaměřená hlavně na lehké stezky, parkové cesty a mix silnice s polní cestou. Nejde o závodní trailovou botu a nemá ji nahrazovat. Má být pohodlná, odolná a dostupná, což zná každý, kdo začínal v terénu.</p>
<p>Na této stránce vidíte Gel-Venture z více obchodů vedle sebe. Průvodce níže popisuje, jak bota sedí, čím je dobrá a v čem jsou její omezení, jak ji porovnat s dalšími trailovými modely a jak vybrat velikost. Širší přehled najdete v kategorii <a href="/trailove-boty/">trailové boty</a>. Dostupnost velikostí se mění, ověřte ji u obchodu.</p>''',
    guide='''<h2>Co Gel-Venture je a není</h2>
<p>Gel-Venture patří do nabídky značky ASICS jako dostupnější terénní bota. Podle nezávislých testů je vhodná hlavně pro chůzi a lehkou turistiku na smíšeném povrchu a pro krátký a nenáročný běh. Recenzenti opakovaně uvádějí, že na technickém a kluzkém terénu má omezenou přilnavost, protože její dezén je mělký. Právě to, že není stavěná pro těžký terén, ji ale dělá rozumnou volbou pro začátečníky a pro každodenní pohyb v přírodě.</p>
<p>Kdo hledá lehčí závodní model s agresivními zuby, najde ho spíš mezi pokročilejšími řadami. Pro obecný přehled značky slouží stránka <a href="/znacka/asics/">ASICS</a>.</p>
<h2>Z čeho se skládá</h2>
<ul><li><strong>Svršek:</strong> prodyšná síť s ochranou špičky. Síť rychle schne, ale v nepříznivém počasí propouští vodu.</li>
<li><strong>Podrážka:</strong> pryžová podešev ASICS s terénním dezénem, na lehké stezky a polní cesty. Zuby nejsou hluboké, takže se bota hodí na pevnější povrch a méně na hluboké bláto.</li>
<li><strong>GEL:</strong> vložka v patě, kterou značka využívá k tlumení nárazů při došlapu.</li>
<li><strong>Mezipodešev:</strong> pěnová vrstva, která určuje pocit z došlapu. U této řady je spíš pevnější než měkká.</li>
<li><strong>Ochrana špičky:</strong> zpevněný přední díl, který chrání před kopnutím do kamene nebo kořene.</li></ul>
<h2>Jak se generace liší</h2>
<p>Řada se vyvíjí postupně a čísla na konci názvu označují generace. Mezi verzemi se mění zejména svršek, tvar podešve a drobné detaily konstrukce. Základní zaměření ale zůstává: dostupná terénní bota. Recenze některých ročníků bývají zaměněné, proto se při porovnávání držte kódu modelu v popisu obchodu. Pokud sháníte konkrétní generaci, vyhledejte její číslo a ověřte barevnost.</p>'''
    + T(['Vlastnost', 'Co od ní čekat', 'Poznámka'], [
        ['Přilnavost', 'dobrá na pevných cestách a lehkém terénu', 'na kluzkém kameni a bahně slabší'],
        ['Odpružení', 'spíše pevnější došlap', 'na delší běh po tvrdém povrchu méně vhodné'],
        ['Prodyšnost', 'dobrá díky síti', 'za deště propouští vodu'],
        ['Hmotnost', 'vyšší než u závodních modelů', 'pro pomalejší tempo a chůzi nevadí'],
        ['Odolnost', 'dostačující na běžné stezky', 'na ostrých kamenech se podrážka opotřebuje rychleji']]) + '''
<h2>Pro koho je vhodná</h2>
<ol><li><strong>Začátečník v terénu:</strong> první bota pro běh po lesních cestách a parcích, když nechcete investovat do speciálního modelu.</li>
<li><strong>Turista na lehkých trasách:</strong> pro nenáročné výlety bez těžkého batohu. Při těžším zatížení se vyplatí zvolit <a href="/trekova-obuv/">trekovou obuv</a>.</li>
<li><strong>Procházky se psem a každodenní pohyb:</strong> pevná podrážka a odolný svršek se hodí do pestrého terénu.</li>
<li><strong>Doplněk k silniční botě:</strong> na dny, kdy trasa vede přes kopce a nezpevněné cesty.</li></ol>
<h2>Gel-Venture a silniční běh</h2>
<p>Při běhu po asfaltu je terénní bota méně pohodlná než silniční, protože zuby podešve se v tvrdém povrchu opotřebovávají a kvůli tužší konstrukci se ztrácí část pružnosti. Pokud trasa vede převážně po zpevněné ploše, vyberte raději <a href="/silnicni-bezecke-boty/">silniční běžecké boty</a>. Pro základní přehled typů si projděte také kategorii <a href="/bezecka-obuv/">běžecké obuvi</a>. Kdo má vyšší hmotnost nebo potřebuje větší tlumení, může se podívat po plněji odpružených modelech jako <a href="/asics-gel-nimbus/">Gel-Nimbus</a> nebo <a href="/asics-gel-kayano/">Gel-Kayano</a>, které jsou ale určené pro silnici.</p>
<p>Pokud chcete lehčí a svižnější model, který zvládne víc rychlosti, porovnejte nabídku s řadou <a href="/asics-novablast/">Novablast</a>. Žádný z těchto modelů ale není terénní, proto jde spíš o doplněk než o náhradu.</p>
<h2>Velikost a střih</h2>
<p>Terénní běžecké boty se vybírají o něco volněji než silniční. Špička musí mít před sebou volný prostor, protože při sestupu se chodidlo posouvá dopředu. Měřte odpoledne, boty zkoušejte v ponožkách, které na stezky nosíte, a nechte volnou délku asi na šířku prstu. Řada sedí spíše standardně, někdo ale uvádí, že se hodí velikost navíc, hlavně při širším chodidle. Spolehlivější než pocit je porovnání délky chodidla se stélkou v tabulce obchodu.</p>
<h2>Počasí a roční období</h2>
<ul><li><strong>Jaro a podzim:</strong> hlavní sezóna, boty zvládnou suché i vlhké cesty.</li>
<li><strong>Léto:</strong> síť dobře větrá, na horkých stezkách je to výhoda.</li>
<li><strong>Zima:</strong> na suchý mráz ano, na sníh a led nemá dezén dostatečnou přilnavost. Zimní chůzi řeší spíš <a href="/zimni-obuv/">zimní obuv</a>.</li>
<li><strong>Déšť:</strong> síť nasákne, bota ale rychle schne. Kdo chce suché nohy, volí membránu.</li></ul>
<h2>Péče o terénní boty</h2>
<p>Po každé túře z podešve vyklepejte kamínky a vyčistěte zuby kartáčem. Svršek omyjte vlažnou vodou, blátivé boty nenechávejte zaschnout. Sušte je při pokojové teplotě s vyndanou stélkou. Pokud se vám původní stélka rychle opotřebuje, vyměňte ji za <a href="/vlozky-do-bot/">vložky do bot</a> se stejným tvarem. Chcete-li svršek chránit před vlhkem, použijte <a href="/impregnace/">impregnaci</a>, i když na síťovinu má jen omezený účinek.</p>
<h2>Prevence zranění</h2>
<p>Při běhu v terénu se častěji zkroutí kotník než na silnici. Pokud jste náchylní, vybírejte vyšší střih nebo využijte <a href="/ortezy-na-kotnik/">ortézy na kotník</a>. Na přetížená místa se dají použít i <a href="/tejpy/">tejpy</a>. Začátečník by měl zvyšovat vzdálenost postupně, protože šlachy a svaly kolem kotníku se zpevňují déle než kondice.</p>
<h2>Co zkontrolovat před objednávkou</h2>
<ul><li>Číslo generace a kód modelu, aby se dala nabídka porovnat s jiným obchodem.</li>
<li>Pánskou, dámskou nebo dětskou verzi a použité značení velikosti.</li>
<li>Zda bota nemá membránu, což ovlivní prodyšnost.</li>
<li>Podmínky vrácení, protože terénní bota se musí vyzkoušet doma na rovné podlaze.</li>
<li>Barvu, protože světlé svršky se po prvním bláte špatně čistí.</li></ul>
<p>Obecný přehled terénních a sportovních bot značky najdete také na stránce <a href="/asics-tenisky/">asics tenisky</a>.</p>''',
    faq=[
        ('Pro koho je ASICS Gel-Venture?', 'Je to vstupní terénní bota pro začátečníky a pro lehkou turistiku. Hodí se na lesní cesty, parky a smíšené trasy, ne na náročný horský terén.'),
        ('Je Gel-Venture vhodná na asfalt?', 'Použít ji můžete, ale není to její hlavní účel. Terénní dezén se na tvrdém povrchu rychleji opotřebuje a konstrukce je tužší než u silničních modelů.'),
        ('Má Gel-Venture dobrou přilnavost?', 'Na pevných cestách a lehkém terénu ano. Recenzenti uvádějí, že na kluzkém kameni a hlubokém bahně je slabší, protože zuby jsou mělké.'),
        ('Je Gel-Venture nepromokavá?', 'Základní provedení má prodyšnou síť, která vodu propouští. Rychle ale schne. Pokud chcete suché nohy za deště, hledejte verzi s membránou.'),
        ('Sedí Gel-Venture větší, nebo menší?', 'Spíše standardně, někteří lidé s širším chodidlem uvádějí, že se jim hodí větší číslo. Porovnejte délku chodidla se stélkou v tabulce obchodu a nechte před špičkou volno.'),
        ('Dá se Gel-Venture použít na turistiku?', 'Ano, na lehké trasy bez těžkého batohu. Pro dlouhé túry s nákladem je lepší trekový model s pevnější konstrukcí a ochranou kotníku.'),
        ('Čím se liší generace Gel-Venture?', 'Hlavně svrškem, tvarem podešve a detaily konstrukce. Základní zaměření na dostupnou terénní botu zůstává. Při porovnání se držte kódu modelu z popisu.'),
        ('Jak čistit terénní boty?', 'Vyklepejte kamínky z dezénu, omyjte svršek vlažnou vodou a kartáčem a sušte při pokojové teplotě. Na topení ani v sušičce je nedávejte, poškodí lepené spoje.'),
        ('Hodí se Gel-Venture na zimu?', 'Na suchý mráz ano, ale na sníh a led nemá dostatečný dezén. Pro zimní chůzi vyberte zimní obuv s teplejším svrškem.'),
        ('Je Gel-Venture dostupná i v dámském provedení?', 'Ano, nabízí se pánská i dámská verze. Rozdíl bývá hlavně v barvách a v rozsahu velikostí, střih je podobný.'),
    ],
)

# ------------------------------------------------------------------ asics-gel-rocket
NEW['asics-gel-rocket'] = dict(
    title='ASICS Gel-Rocket – %pocet% a průvodce výběrem',
    desc='ASICS Gel-Rocket: sálová obuv na volejbal, házenou, badminton a squash. Stabilita, odpružení, velikost a péče. V nabídce nyní %pocet%.',
    intro='''<p>ASICS Gel-Rocket je řada sálové obuvi určená pro halové sporty: volejbal, házenou, badminton a squash. Je to bota pro pohyb do stran, rychlé zastavení a krátké sprinty na parketách nebo na umělém povrchu v tělocvičně. Bývá označována jako vstupní až střední úroveň, takže se hodí pro rekreační hráče, školní a oddílové sporty a každého, kdo chce stabilní botu bez nároků na závodní vybavení.</p>
<p>Na této stránce vidíte Gel-Rocket z více obchodů vedle sebe. Průvodce níže vysvětluje, čím se sálová bota liší od běžecké, co znamená GEL a Trusstic, jak vybrat velikost a jak se o obuv starat. Širší přehled najdete v kategoriích <a href="/salova-obuv/">sálové obuvi</a> a <a href="/volejbalova-obuv/">volejbalové obuvi</a>. Dostupnost velikostí se průběžně mění, ověřte ji u obchodu.</p>''',
    guide='''<h2>Co je sálová obuv</h2>
<p>Sálová bota se od běžecké liší téměř ve všem. Mívá nízký střih, tužší bočnice, širší patu a podrážku z hladké gumy, která nezanechává stopy na podlaze. Pohyb v hale je ostrý a skokový, proto bota musí držet chodidlo při náhlé změně směru a při dopadu po výskoku. Běžecká bota je naopak stavěná na pohyb dopředu a při bočním zatížení se může podlomit. Pokud chodíte do haly pravidelně, sálová obuv vám pomůže předejít zkroucení kotníku.</p>
<p>Obecný přehled značky najdete na stránce <a href="/znacka/asics/">ASICS</a>, a kdo hledá specializovanou obuv pro jiný sport, může se podívat do kategorie <a href="/basketbalova-obuv/">basketbalové obuvi</a>.</p>
<h2>Z čeho se Gel-Rocket skládá</h2>
<ul><li><strong>Svršek:</strong> prodyšná síť doplněná syntetickými zesíleními, která drží tvar boty.</li>
<li><strong>GEL:</strong> měkká vložka v patě, kterou ASICS využívá ke zmírnění nárazů při došlapu a doskoku.</li>
<li><strong>Trusstic:</strong> tvarovaný prvek ve střední části podešve. Podle výrobce snižuje hmotnost a zároveň zachovává pevnost boty a brání nadměrnému překrucování.</li>
<li><strong>Zvýšené okraje podešve:</strong> pomáhají při bočních pohybech a stabilizují chodidlo.</li>
<li><strong>Gumová podešev:</strong> světlá nebo béžová, určená pro parkety a umělé podlahy v hale.</li></ul>
<h2>Pro které sporty se hodí</h2>'''
    + T(['Sport', 'Proč Gel-Rocket sedí', 'Na co dát pozor'], [
        ['Volejbal', 'stabilita při doskoku a boční pohyb', 'pokročilí hráči mohou chtít vyšší úroveň odpružení'],
        ['Házená', 'dobré držení při změnách směru', 'při hře na tvrdém povrchu hodnoťte opotřebení podešve'],
        ['Badminton', 'lehká konstrukce a přilnavost na hale', 'pro vysokou úroveň existují specializované modely'],
        ['Squash', 'boční stabilita a nemarkující podešev', 'zkontrolujte, zda hala povoluje danou podešev'],
        ['Školní tělocvik', 'dostupná a bezpečná bota pro všestrannou hru', 'děti rychle vyrostou, volte s rezervou']]) + '''
<h2>Čím se liší od běžecké a od tenisové obuvi</h2>
<p>Běžecká obuv je měkčí, vyšší v patě a má podrážku určenou pro silnici. V hale by se bota při úskoku vychýlila a špatně by držela. <a href="/tenisova-obuv/">Tenisová obuv</a> je naopak stavěná pro venkovní povrchy a má jiný profil podešve. Pro halové sporty vybírejte sálové modely, jinak se zhorší přilnavost a bezpečnost. Pokud hledáte botu na trénink v posilovně, hodí se spíš <a href="/treninkova-obuv/">tréninková obuv</a> s rovnou a stabilní podrážkou.</p>
<h2>Velikost a střih</h2>
<p>Sálové boty by měly sedět pevně, aby chodidlo při bočním pohybu neklouzalo. Špička musí mít volný prostor, protože při zastavení se chodidlo posouvá dopředu. Obchody uvádějí, že se Gel-Rocket hodí spíše o půl čísla větší, proto změřte chodidlo odpoledne a porovnejte délku se stélkou v tabulce. Zkoušejte boty v ponožkách, které do haly nosíte. Pokud nosíte vložky, vyměňte původní stélku za novou a ověřte pohodlí.</p>
<p>Pro děti platí stejně, jen s větší rezervou. Dětské boty mají omezenější tlumení, ale dětské chodidlo se mění rychle. Úzce ušitá bota v době růstu není rozumná volba, lépe vybrat pevnější provedení s přiměřenou rezervou.</p>
<h2>Kdy bota doslouží</h2>
<p>Hala zatěžuje obuv jinak než asfalt. Podešev se opotřebovává na bocích a pod palcem, stélka ztrácí odpružení a střed boty změkne. Znamení, že je čas na novou botu: hladká podešev bez dezénu, rozpadající se pěna v patě, bolest kolen nebo chodidel po tréninku. Pravidelnější hráči mění boty obvykle častěji než lidé, kteří chodí do haly občas.</p>
<h2>Péče a skladování</h2>
<ul><li>Sálovou obuv nenoste venku, písek a špína ničí gumovou podešev.</li>
<li>Podešev otírejte vlhkým hadříkem, aby se zachovala přilnavost.</li>
<li>Po tréninku boty vyvětrejte a vyjměte stélku, aby uschla.</li>
<li>Nesušte je na topení, lepené spoje a pěna se tím poškozují.</li>
<li>Sportovní ponožky a <a href="/vlozky-do-bot/">vložky do bot</a> měňte včas, snižují tření a zápach.</li></ul>
<h2>Ochrana kotníku a kolen</h2>
<p>V halových sportech jsou časté zranění kotníku, hlavně při doskoku a změně směru. Boty s dobrou stabilitou pomáhají, ale neřeší všechno. Pokud vás kotník dříve trápil, zvažte <a href="/ortezy-na-kotnik/">ortézy na kotník</a> a při přetížení kolene <a href="/ortezy-na-koleno/">ortézy na koleno</a>. Pro lehčí fixaci se někdy používají i <a href="/tejpy/">tejpy</a>. Správně zvolená bota je ale základ. Pokud sport provozujete často, sledujte i <a href="/sportovni-ponozky/">sportovní ponožky</a>, které snižují tření a zabraňují puchýřům.</p>
<h2>Co zkontrolovat před objednávkou</h2>
<ul><li>Pro jaký sport je bota určená a jakou úroveň hráče uvádí výrobce.</li>
<li>Barvu a typ podešve, protože některé haly vyžadují nemarkující podrážku.</li>
<li>Pánské, dámské, nebo dětské provedení a značení velikostí.</li>
<li>Kód modelu a generaci, protože starší ročníky mohou být zlevněné a méně dostupné ve všech velikostech.</li>
<li>Podmínky vrácení, aby bylo možné botu doma zkusit na čisté podlaze.</li></ul>
<p>Pro srovnání vedle sebe ocení hráči také přehled sportů v kategoriích <a href="/volejbal/">volejbal</a>, <a href="/hazena/">házená</a> a <a href="/squash/">squash</a>, kde najdou další vybavení k hale.</p>''',
    faq=[
        ('Pro jaké sporty je ASICS Gel-Rocket?', 'Je určená pro halové sporty: volejbal, házenou, badminton a squash. Bývá řazena k modelům pro rekreační a středně pokročilé hráče.'),
        ('Co znamená GEL u Gel-Rocket?', 'Je to měkká vložka v patě, kterou ASICS používá ke zmírnění nárazů. Pomáhá při došlapu a při doskoku po výskoku.'),
        ('Co je Trusstic?', 'Tvarovaný prvek ve střední části podešve. Podle výrobce snižuje hmotnost a zároveň zachovává pevnost, aby se bota nadměrně nepřekrucovala při rychlých změnách směru.'),
        ('Je Gel-Rocket vhodná na běhání?', 'Ne, je určená do haly. Podešev a střih jsou navrženy pro boční pohyb, na běh venku nebo po asfaltu se nehodí.'),
        ('Dá se Gel-Rocket nosit venku?', 'Nedoporučuje se. Venkovní povrch rychle ničí gumovou podešev určenou pro parkety a bota navíc může zanechávat stopy v hale.'),
        ('Sedí Gel-Rocket větší, nebo menší?', 'Prodejci často uvádějí, že spíše o půl čísla větší. Změřte chodidlo odpoledne a porovnejte délku se stélkou v tabulce obchodu.'),
        ('Jaký je rozdíl mezi sálovou a běžeckou obuví?', 'Sálová bota má nízký střih, pevné bočnice a hladkou podešev pro boční pohyb a doskok. Běžecká je měkčí a určená pro pohyb dopředu po silnici.'),
        ('Hodí se Gel-Rocket pro děti?', 'Ano, pro školní tělocvik a oddílové sporty. U dětí volte s malou rezervou a sledujte, zda bota nesvírá, protože chodidlo rychle roste.'),
        ('Jak dlouho vydrží sálová obuv?', 'Záleží na četnosti tréninků a povrchu. Pokud je podešev hladká, pěna v patě měkká a po tréninku bolí kolena nebo chodidla, je čas na novou botu.'),
        ('Je Gel-Rocket dostupná v dámském provedení?', 'Ano, nabízí se pánská i dámská verze. Liší se hlavně barvami a rozsahem velikostí, funkce zůstávají podobné.'),
    ],
)

# ------------------------------------------------------------------ puma-smash
NEW['puma-smash'] = dict(
    title='Puma Smash – %pocet% a průvodce výběrem',
    desc='Puma Smash: retro tenisky s tenisovým původem. Rozdíl mezi Smash v2 a 3.0, materiály, velikost a styling. V nabídce nyní %pocet%.',
    intro='''<p>Puma Smash je nízká retro tenisky s kořeny v tenisovém světě. Jednoduchý střih, hladký svršek, formstrip po boku a plochá podrážka z ní dělají univerzální městskou botu, která jde k džínám, k šortkám i k sukni. V nabídce najdete především modely Smash v2 a novější Smash 3.0 v kůži, semiši a syntetických materiálech, v pánských, dámských i dětských velikostech.</p>
<p>Na této stránce vidíte Puma Smash z různých obchodů vedle sebe. Průvodce níže popisuje původ modelu, rozdíl mezi generacemi, materiály, velikost, péči a kombinace s oblečením. Další tenisky značky najdete na stránce <a href="/puma-tenisky/">puma tenisky</a> a v kategorii <a href="/tenisky/">tenisky</a>. Dostupnost velikostí a barev ověřte u konkrétního obchodu.</p>''',
    guide='''<h2>Původ a vývoj</h2>
<p>Podle značky Puma sahá kolekce Smash do šedesátých let, kdy šlo o kurtovou botu, která soupeřila s dalšími slavnými tenisovými modely své doby. Některé zdroje uvádějí rok 1968, jiné mluví obecně o sedmdesátých letech, proto je bezpečnější držet se tvrzení, že jde o desítky let starý model. V novější době se Smash vrátil v retro provedení a postupně dostal vylepšenou verzi.</p>
<p>Verze Smash v2 přinesla podle značky vylepšené podrážky s lepší přilnavostí a pohodlnějším odpružením, přičemž zachovala původní siluetu. Smash 3.0 je pokračování řady, které vychází ze stejného střihu. Vždy ale platí, že konkrétní materiály a detaily se mezi barevnostmi liší.</p>
<h2>Přehled verzí a materiálů</h2>'''
    + T(['Provedení', 'Typický materiál', 'Charakter'], [
        ['Kožené', 'hladká kůže nebo syntetická kůže', 'snadno se čistí, působí upraveně'],
        ['Semišové', 'semiš nebo jeho napodobenina', 'měkčí vzhled, vyžaduje opatrnější péči'],
        ['Buck / nubuk', 'syntetický nubuk', 'jemný povrch bez klasické kůže'],
        ['Textilní nebo kombinované', 'síť, plátno, kombinace', 'lehčí a vzdušnější do léta'],
        ['Dětské', 'zmenšené provedení', 'velikosti se značí jinak než u dospělých']]) + '''
<p>Tabulka je orientační. Značka obměňuje svršky mezi sezónami a stejný název může patřit botě s jiným materiálem. Rozhodující je popis u nabídky.</p>
<h2>Jak vypadá a jak se nosí</h2>
<ul><li><strong>Střih:</strong> nízký, klasický, s hladkým svrškem bez zbytečných zdobení.</li>
<li><strong>Formstrip:</strong> typický pruh po boku, který značka používá už desítky let.</li>
<li><strong>Podrážka:</strong> plochá pryžová, určená pro městský chodník.</li>
<li><strong>Stélka:</strong> u novějších verzí s vylepšeným tlumením, ale stále spíše úsporná.</li>
<li><strong>Šněrování:</strong> klasické, dobře se nastavuje podle šířky nártu.</li></ul>
<h2>Smash, nebo jiné retro tenisky Puma</h2>
<p>Pokud vás zajímá nízká retro bota, porovnejte Smash s dalšími modely značky. <a href="/puma-suede/">Puma Suede</a> je ikonou klasického semišového stylu, <a href="/puma-speedcat/">Speedcat</a> má tvar inspirovaný motorsportem a <a href="/puma-palermo/">Palermo</a> vychází z terasové estetiky. Smash je z nich nejklidnější a nejméně výrazný, takže se hodí tam, kde chcete botu, která nepůsobí příliš módně a nemá urážet pohled.</p>
<p>Z jiných značek najdete podobné čisté nízké tenisky u adidasu, například <a href="/adidas-stan-smith/">Stan Smith</a> nebo <a href="/adidas-superstar/">Superstar</a>. Přehled značky je na stránce <a href="/znacka/puma/">Puma</a>.</p>
<h2>Velikost a střih</h2>
<p>Smash sedí spíše standardně. Špička má dostatek místa pro běžné chodidlo a pata drží dobře. U semišových a kožených verzí se materiál po několika dnech nošení mírně rozchodí, takže není potřeba brát větší číslo. Pokud jste mezi velikostmi, rozhodněte podle ponožek: do tenkých vezměte menší číslo, do silnějších větší. Nejpřesnější je změřit délku chodidla a porovnat ji se stélkou v tabulce obchodu.</p>
<p>U dětí je třeba počítat s růstem. Dětské Smash mají menší tlumení než sportovní dětská obuv, na každodenní nošení ale stačí. Kdo hledá <a href="/damske-tenisky/">dámské tenisky</a>, může si vybrat podle barvy, protože střih je shodný a liší se hlavně rozsah velikostí.</p>
<h2>Čím se hodí a čím ne</h2>
<ol><li><strong>Město a každodennost:</strong> chůze po chodníku, škola, práce, cestování.</li>
<li><strong>Styling:</strong> jednoduchý tvar se hodí k džínám, chinos, šortkám, sukním i šatům.</li>
<li><strong>Tenis:</strong> původ je tenisový, ale dnes není určená pro hru. Pro kurt vyberte <a href="/tenisova-obuv/">tenisovou obuv</a>.</li>
<li><strong>Běh a trénink:</strong> ne, nemá tlumení ani oporu. Použijte <a href="/sportovni-obuv/">sportovní obuv</a>.</li>
<li><strong>Zima a déšť:</strong> kožené verze zvládnou lehký déšť po impregnaci, semišové raději ne.</li></ol>
<h2>Péče a čištění</h2>
<p>Kůži otřete vlhkým hadříkem, případně použijte jemný čisticí prostředek. Semiš kartáčujte nasucho a nenamáčejte. Textilní svršek čistěte kartáčkem s vlažnou vodou. Před nošením v deštivém období pomůže <a href="/impregnace/">impregnace</a>, u semiše použijte přípravek určený přímo pro něj. Podešvi se vyplatí občas umýt kartáčkem. Bílé podešve časem žloutnou, proces zpomalíte tím, že boty nenecháte na přímém slunci.</p>
<p>Boty nesušte na topení a nedávejte je do pračky. Teplo zpravidla poškozuje lepení mezi svrškem a podešví, takže se spoj časem rozevře. Když se stélka rozjede dřív, než čekáte, najdete náhradu mezi <a href="/vlozky-do-bot/">vložkami do bot</a>. Pro boty, které chcete chránit před zápachem, se hodí i <a href="/doplnky-k-obuvi/">doplňky k obuvi</a>.</p>
<h2>Jak kombinovat</h2>
<p>Bílá nebo světlá varianta jde ke všemu a dodá outfitu čistý a upravený dojem. Tmavé a semišové barvy se hodí na podzim, svrchní vrstvu volte klidnější. K ponožkám: kdo nosí nízké ponožky, ocení <a href="/sportovni-ponozky/">sportovní ponožky</a> s kratším střihem, které zůstanou skryté. K oblekům a formálnímu oblečení nepatří. Při ladění barev vyjděte z nejklidnější části oblečení a bota k ní jen doplní tón.</p>
<h2>Co zkontrolovat před objednávkou</h2>
<ul><li>Zda jde o Smash v2, nebo 3.0 a jaký je materiál svršku.</li>
<li>Barvu a kód modelu, protože podobné barevnosti se liší jen odstínem.</li>
<li>Pánské, dámské, nebo dětské provedení a značení velikosti.</li>
<li>Podmínky vrácení a lhůtu na vyzkoušení.</li>
<li>Zda obchod uvádí originální krabici a štítek.</li></ul>''',
    faq=[
        ('Kdy vznikl model Puma Smash?', 'Podle značky sahá kolekce Smash do šedesátých let. Zdroje se v přesném roce liší, proto je bezpečné říct, že jde o desítky let starý tenisový model, který se vrátil v retro provedení.'),
        ('Co přinesla verze Smash v2?', 'Podle značky vylepšené podrážky s lepší přilnavostí a pohodlnějším odpružením při zachování původní siluety.'),
        ('Čím se liší Smash v2 a Smash 3.0?', 'Obě vychází ze stejného nízkého střihu. Liší se detaily konstrukce a použitými materiály. Rozhodující je popis konkrétní barevnosti u nabídky.'),
        ('Jsou Puma Smash vhodné na tenis?', 'Původ je tenisový, dnes jsou ale městské tenisky. Na hru použijte tenisovou obuv s oporou pro boční pohyb a vhodnou podešví.'),
        ('Sedí Puma Smash větší, nebo menší?', 'Spíše standardně. Pokud váháte mezi čísly, rozhodněte podle ponožek a porovnejte délku chodidla se stélkou v tabulce obchodu.'),
        ('Jak čistit kožené Smash?', 'Vlhkým hadříkem a jemným čisticím prostředkem. Nenamáčejte je, nesušte na topení a občas použijte impregnaci, aby kůže lépe odolávala vlhku.'),
        ('Jak pečovat o semišové Smash?', 'Kartáčujte je nasucho měkkým kartáčkem a nenamáčejte. Před nošením v dešti použijte impregnaci určenou pro semiš.'),
        ('K čemu se Smash nosí?', 'Hodí se k džínám, šortkám, sukním i šatům. Jednoduchý nízký střih nepůsobí rušivě a snadno se kombinuje. K formálnímu oblečení nepatří.'),
        ('Dají se Smash nosit do zimy?', 'Na suchý chladný den ano, nemají ale zateplenou podšívku ani nepromokavý svršek. Na sníh a slotu zvolte zimní obuv.'),
        ('Má Smash dětské velikosti?', 'Ano, nabízí se menší velikosti pro děti. Značení se může lišit od dospělých, sledujte proto délku chodidla v centimetrech.'),
    ],
)


# ---- extra sections (length)
EXTRA = {}
EXTRA['adidas-terrex'] = """
<h2>Terrex v zimě a v nepříznivém počasí</h2>
<p>Boty s membránou zvládnou mokrý sníh a rozbahněné cesty, pokud ale teplota klesne hodně pod bod mrazu, přestane stačit i dobrý svršek. Většina nízkých Terrex není izolovaná, a proto je dobré spoléhat na silnější ponožky a delší gamaše. Podrážka Continental drží na mokrých kamenech, na ledu ovšem žádná běžná podrážka nepomůže. Na zledovatělé stezky patří na boty <a href="/nesmeky/">nesmeky</a>, které se navlékají přes obuv.</p>
"""
EXTRA['adidas-adilette'] = """
<h2>Adilette pro děti a pro rodiny</h2>
<p>Do vody se hodí pantofle, které se nesvlékají z nohy, ale také ty, které se dají snadno nazout a které si dítě obuje samo. Na rodinné dovolené se často vyplatí mít pro každého jedny pantofle na pláž a jedny na pokoj, protože písek a sůl pěnu rychle unavují. Před odjezdem zkontrolujte, zda je velikost označená uvnitř pantofle, protože se po letech snadno zamění. Rodiny, které cestují k vodě pravidelně, mohou do tašky přidat <a href="/plavecke-pomucky/">plavecké pomůcky</a> a lehký <a href="/bazeny/">bazén</a> pro nejmenší na zahradu.</p>
<h2>Kolik jich vlastně potřebujete</h2>
<p>V praxi stačí jedny pantofle na vodu a druhé na doma. Pantofle, které se namáčejí v chlóru, nechte schnout zvlášť, protože chlor mění barvu a lehce poškozuje pásek. Ty, které nosíte doma, vydrží déle, protože se tolik neohýbají a nenamáčejí. Pokud pantofle skončí v pračce, ztratí tvar a podešev se může odlepit, proto zůstaňte u ručního omývání.</p>
"""
EXTRA['asics-gel-venture'] = """
<h2>Jak začít s během v terénu</h2>
<p>Kdo přechází ze silnice do lesa, musí počítat s pomalejším tempem. Nerovný povrch zatěžuje jiné svaly, zejména stabilizátory kolem kotníku a kolen. Vyberte si trasu bez prudkých kopců, běhejte kratší vzdálenost a nechte tělo přivyknout. Boty tohoto typu odpouštějí chyby, protože jsou pevné a nevedou k extrémně přesnému došlapu. Až budete chtít víc rychlosti nebo záběru, přejdete na lehčí a agresivnější model.</p>
<h2>Kdy je čas na novou botu</h2>
<p>Terénní dezén se opotřebuje na špičce a na vnějším okraji paty. Pokud je zub zaoblený a pata zešikmená, bota ztrácí přilnavost i stabilitu. Pěna se po čase zhutní a odpružení se zhorší. Obecně platí, že čím víc se běhá po tvrdém povrchu, tím dříve je potřeba boty vyměnit. Při chůzi po lese vydrží déle než při pravidelném běhu.</p>
"""
EXTRA['asics-gel-rocket'] = """
<h2>Jak se bota chová při hře</h2>
<p>Při výskoku a doskoku se zátěž přenáší přes patu a střed chodidla. Bota s dobrou vložkou v patě tento náraz zmírní, ale rozhodující zůstává technika dopadu. Při bočním pohybu drží podešev s širšími okraji, takže se chodidlo nepřevaluje. Při rychlém zastavení pomáhá gumová podešev, která na parketách klouže přiměřeně: dost, aby se dalo otočit, a ne tolik, aby se kolena zbytečně namáhala. Pokud bota klouže příliš, otřete podešev vlhkým hadříkem, často stačí odstranit prach z haly.</p>
<h2>Jak se připravit na sezónu</h2>
<p>Před začátkem sezóny zkontrolujte stav podešve, stélky a tkaniček. Nové boty rozchoďte několik dní v tělocvičně před prvním zápasem. Vezměte si ponožky, ve kterých budete hrát, a zkontrolujte, zda se špička neotlačuje. U dětí platí, že rostoucí chodidlo potřebuje kontrolu zhruba každou sezónu. Dobře zvolená bota pomůže snížit únavu a udrží soustředění na hře, ne na bolavých nohou.</p>
<h2>Rekreační a závodní hráč</h2>
<p>Pro rekreační hráče, kteří chodí do haly jednou týdně, je Gel-Rocket rozumná volba, protože nabízí pevnost bez zbytečných funkcí. Pravidelný závodní hráč může potřebovat víc odpružení, lehčí svršek nebo specializovaný model pro konkrétní sport. Rozdíl se projeví v hmotnosti a v tom, jak bota reaguje na ostré změny směru. Ať jste kdekoli, základní pravidlo zůstává: bota musí sedět pevně a nesmí tlačit.</p>
"""
EXTRA['puma-smash'] = """
<h2>Jak odlišit generace při nákupu</h2>
<p>Rozlišit v2 a 3.0 na fotografii nemusí být snadné, protože střih je podobný. Hledejte označení v názvu nabídky a kód modelu v popisu. Starší barevnosti se prodávají souběžně s novými, proto se může stát, že stejně vypadající boty mají odlišné stélky a podešve. Pokud vám záleží na konkrétní verzi, porovnejte popis u více obchodů a vybírejte takový, který ji jasně uvádí.</p>
<h2>Retro tenisky a pohodlí</h2>
<p>Retro tenisky jsou stavěné hlavně na vzhled a krátké vzdálenosti. Při celodenní chůzi městem si všimnete tvrdší podešve a slabšího odpružení než u dnešních běžeckých modelů. Kdo chodí hodně, může přidat měkčí vložku, případně střídat s botou z kategorie <a href="/bezecka-obuv/">běžecké obuvi</a>. Pro krátké městské úseky, cestu do práce a večerní výlet ale Smash svými proporcemi stačí a dobře drží patu.</p>
<h2>Smash v šatníku</h2>
<p>Jednoduchá bota je výhodná tím, že se dá nosit často a drží svůj tvar. Neutrální barevnosti zvládnou celý rok, výraznější detaily, například barevný formstrip nebo odlišná podešev, přidají outfitu charakter. Pro rodinu je rozumné vybrat pro každého jednu klasickou barvu a nemíchat příliš odstínů.</p>
"""
for k, v in EXTRA.items():
    NEW[k]['guide'] += v

# ---- extra sections 2 (length)
EXTRA2 = {}
EXTRA2['adidas-adilette'] = """
<h2>Nošení v šatnách, saunách a na veřejných místech</h2>
<p>Hlavní smysl pantofli je oddělit chodidlo od podlahy, po které chodí mnoho lidí. V šatnách, sprchách a kolem bazénu se na vlhkých plochách drží plísně a kožní infekce, proto se vyplatí pantofle používat důsledně a nechodit bosky. Po použití je opláchněte, ať se na nich nehromadí zbytky mýdla a chloru. V sauně nejsou vhodné: hmota se zahřívá a podešev se může deformovat. Pokud pantofle nosíte i mimo vodu, oddělte si jedny na hygienu a druhé na běžné nošení, abyste je nemuseli neustále dezinfikovat.</p>
<h2>Jak poznat opotřebení</h2>
<p>Pantofle se opotřebují na patě a pod palcem, kde se podešev nejvíc vyšlapává. Když je stélka vyhloubená, pásek povolený nebo dezén hladký, je čas na výměnu. Pásek, který začne škrtit nebo drhnout, se po čase už nespraví. Včasná výměna ušetří bolest chodidel i uklouznutí na mokré dlažbě.</p>
"""
EXTRA2['asics-gel-venture'] = """
<h2>Výhody a omezení stručně</h2>
<p>Mezi výhody patří dostupná konstrukce, odolný svršek, pevný střed a dobrá prodyšnost v teple. Omezení tvoří mělký dezén, vyšší hmotnost a pevnější odpružení, které při delším běhu po tvrdém povrchu méně šetří klouby. Pokud víte, že trasa povede přes bláto nebo mokrý kámen, hledejte model s agresivnějšími zuby. Pokud budete hlavně chodit a občas běžet po parkových cestách, Gel-Venture splní, co od ní čekáte.</p>
<h2>Jak ji kombinovat s ponožkami a doplňky</h2>
<p>V terénu se vyplatí funkční ponožky bez švů, které odvádějí vlhkost, a při chladnějším počasí delší střih proti kamínkům a lístí. Při delším pohybu v lese pomůže lehká ledvinka na klíče a drobnosti. Kdo běhá s lahví, ocení pas nebo malou vestu. Přílišná výbava zpomaluje, takže začněte jednoduše a přidávejte až podle potřeby.</p>
<p>Před první trasou si zkontrolujte, zda tkaničky drží uzel. Kratší tkaničku není nutné vyměňovat, stačí použít dvojitý uzel a zastrčit konec pod šněrování. Při sestupu je vhodné utáhnout šněrování těsněji kolem nártu, aby se chodidlo neposouvalo dopředu a palec nenarážel do špičky.</p>
"""
EXTRA2['asics-gel-rocket'] = """
<h2>Jak se bota liší podle povrchu haly</h2>
<p>Parkety, palubovka a umělé podlahy se chovají odlišně. Na dřevě bota obvykle drží dobře, pokud je podlaha čistá a bez prachu. Na umělých površích bývá přilnavost vyšší a je třeba hlídat, aby se noha při prudkém zastavení nezasekla. Jestliže hrajete na různých podlahách, vyzkoušejte botu na každé a podle toho upravte šněrování. Pokud halu spravuje škola nebo obec, informujte se o pravidlech pro podešev.</p>
<h2>Šněrování a stabilita</h2>
<p>Dobré šněrování je při halových sportech důležité stejně jako samotná bota. Utáhněte nárt pevně, ale ne tak, aby tlačil, a kotník fixujte posledním párem oček. Pokud se vám pata zvedá, zkuste uzel na posledním oku, tzv. běžecký uzel, který zafixuje kotník. Při vyšší zátěži kontrolujte, zda se tkaničky během hry nepovolují, a přidejte dvojitý uzel.</p>
<h2>Kdy zvolit jiný model</h2>
<p>Pokud hrajete jen badminton a hledáte lehčí botu, vyplatí se porovnat nabídku v kategorii <a href="/badminton/">badminton</a>. Kdo se věnuje hlavně squashi, může hledat model s odolnější podešví a přísnější fixací boků. Rozdíly se projeví v hmotnosti a tuhosti a Gel-Rocket zůstává univerzální volbou, která dobře funguje napříč halovými sporty.</p>
"""
EXTRA2['puma-smash'] = """
<h2>Pro koho je Smash dobrá volba</h2>
<p>Hodí se lidem, kteří hledají čistou nízkou botu bez výrazného designu a nechtějí platit za módní novinku. Je vhodná pro začátečníky v retro obuvi, protože jednoduchý tvar odpouští chyby v kombinaci s oblečením. Studenti, kancelářští pracovníci a lidé, kteří potřebují univerzální botu na každý den, ocení, že se dá nosit i v rozdílných prostředích. Naopak ti, kdo chtějí výrazný vzhled nebo silné tlumení, najdou vhodnější modely jinde.</p>
<h2>Sezónní tipy</h2>
<ul><li><strong>Jaro:</strong> světlé a kožené verze, snadno se čistí po dešti.</li>
<li><strong>Léto:</strong> textilní nebo perforovaný svršek, nižší ponožky.</li>
<li><strong>Podzim:</strong> semiš a tmavší barvy, impregnace předem.</li>
<li><strong>Zima:</strong> jen na suché dny, jinak zimní obuv.</li></ul>
<h2>Jak prodloužit životnost</h2>
<p>Střídejte páry, aby se pěna stihla vrátit do původního tvaru. Používejte napínáky nebo vycpávky z papíru, které drží špičku v tvaru. Skladujte je na suchém místě mimo slunce a nenechávejte je zabalené ve vlhku. U bílé podešve pomáhá pravidelné omytí a ochrana před přímým teplem. Drobné poškrábání kůže se dá zakrýt krémem na kůži ve stejné barvě.</p>
"""
for k, v in EXTRA2.items():
    NEW[k]['guide'] += v

NEW['asics-gel-rocket']['faq'] = list(NEW['asics-gel-rocket']['faq']) + [
    ('Kdy vyměnit sálové boty u dítěte?', 'Jakmile se špička dotýká přední hrany nebo dítě hlásí tlak na prstech. Rostoucí chodidlo potřebuje kontrolu zhruba jednou za sezónu, i když je bota na pohled v pořádku.')]
NEW['puma-smash']['faq'] = list(NEW['puma-smash']['faq']) + [
    ('Jak poznám originální Puma Smash?', 'Kupujte u ověřených obchodů, porovnejte kód modelu s kódem na štítku uvnitř boty a zkontrolujte kvalitu šití a formstripu. Podezřele nízká cena je varovný signál.'),
    ('Dají se Smash prát v pračce?', 'Nedoporučuje se. Voda a vysoká teplota poškozují lepení i kůži či semiš. Čistěte ručně vlhkým hadříkem nebo kartáčkem a sušte při pokojové teplotě.')]
NEW['puma-smash']['guide'] += """
<h2>Šněrování podle tvaru chodidla</h2>
<p>Při vyšším nártu vynechte jedno oko ve střední části, aby tkanička netlačila na šlachy. Při širším chodidle nechte šněrování volnější nad špičkou a utáhněte až u kotníku. Pokud pata sjíždí, zkuste na posledním oku zafixovat uzel dvojitým protažením. Správně nastavené šněrování zlepší pohodlí víc než výměna celé boty.</p>"""
