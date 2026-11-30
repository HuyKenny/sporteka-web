"""sporteka.cz — wave 35b (30. 11. 2026): long texts for the new categories trekove-sandaly, cyklisticke-plastenky
and nepromokave-batohy. General information only, no prices, no product counts, no medical promises.
Brand links only for slugs in scripts/znacky_slugy.txt (Chaco is not in the list, so it is not linked).
Left out (not verifiable): specific models, test results, exact hydrostatic-head thresholds that vary by maker.
Facts used: IPX7 = immersion about 1 m for 30 min, IPX8 = longer/deeper as declared by maker; roll-top must be folded
repeatedly (at least 3 turns is the usual maker advice); waterproof vs water-resistant is not a protected term for bags.
"""
from texty_vlna1a import T

NEW = {}

# ------------------------------------------------------------------ trekove-sandaly
NEW['trekove-sandaly'] = dict(long=True,
    title='Trekové sandály a turistické sandály – výběr',
    desc='Trekové a turistické sandály: páskování, podrážka, vodní vs. horské modely, dětské, velikost a šířka. Porovnejte nabídky českých obchodů.',
    intro='<p><strong>Trekové sandály</strong> jsou letní obuv, která drží nohu pevně jako lehká bota, ale nechává ji větrat a schnout. Od klasických pantofle či žabek se liší zadním pásem, nastavitelným páskováním a podrážkou s vyšším profilem, která zvládne kameny, kořeny i mokrou skálu. Hledáte-li <strong>turistické sandály</strong> na hory, městské cesty, kempování nebo brodění potoků, tohle je kategorie, kde je porovnáte na jednom místě.</p>'
          '<p>Najdete tu modely od značek <a href="/znacka/teva/">Teva</a>, <a href="/znacka/keen/">Keen</a>, <a href="/znacka/kilpi/">Kilpi</a>, <a href="/znacka/salomon/">Salomon</a>, <a href="/znacka/merrell/">Merrell</a>, <a href="/znacka/hannah/">Hannah</a>, <a href="/znacka/alpine-pro/">Alpine Pro</a>, <a href="/znacka/hi-tec/">Hi-Tec</a> a mnoha dalších, pánské, dámské i dětské. U každého produktu uvidíte nabídky českých e-shopů a nákup dokončíte u vybraného obchodu. Širší výběr letní obuvi je v nadřazené kategorii <a href="/sandaly/">sportovní sandály</a>.</p>',
    guide='<h2>Čím se trekový sandál liší od obyčejného</h2>'
          '<p>Obyčejný sandál drží nohu jedním či dvěma pásky přes nárt. Trekový sandál má víc opěrných bodů: pás přes nárt, pás kolem paty a často i pás přes prsty nebo kolem kotníku. Díky tomu se chodidlo v obuvi při sestupu nepohybuje dopředu a dozadu a nebolí vás špičky. Další rozdíl je v podrážce. Ta bývá z pryže s hlubším vzorem, má tvarovanou stélku s oporou klenby a mezipodešev, která tlumí nárazy z nerovného terénu. Pro delší chůzi je tohle důležitější než samotný vzhled.</p>'
          '<p>Sandál nikdy nenahradí vysokou botu v náročném horském terénu. Neposkytne ochranu proti zvrtnutí kotníku a nechrání prsty před kamenem. Zato je skvělý na kempování, dlouhé městské procházky, cesty po cestách a stezkách bez velkého převýšení, vodácké akce a horké dny, kdy se v botě nedá dýchat. Pro náročnější trasy se podívejte do kategorií <a href="/trekova-obuv/">trekové obuvi</a> nebo <a href="/nizke-trekove-boty/">nízkých trekových bot</a>.</p>'
          '<h2>Druhy páskování</h2>'
          + T(['Typ', 'Jak drží nohu', 'Hodí se na'], [
              ['Tři pásy se suchým zipem', 'nárt, pata a kotník se dotahují zvlášť', 'celodenní chůze, měnící se šířka nohy'],
              ['Jeden zapínací pás přes nárt a pata', 'jednodušší konstrukce, rychlé nasazení', 'kemp, procházky, cesta autem'],
              ['Kombinace pásku a šněrování', 'šňůrka nebo rychlošněrování přes nárt', 'přesné nastavení, delší túry'],
              ['Uzavřená špička se sandálovým vrškem', 'chrání prsty, zbytek je otevřený', 'kamenitý terén, brodění, děti'],
              ['Vodní model s řemínky z popruhu', 'rychle schne, nevsakuje vodu', 'potoky, kánoe, pláž']]) +
          '<p>Suchý zip je nejrozšířenější. Umožní upravit utažení během dne, což oceníte, když ráno vyrazíte s menším otokem a odpoledne máte nohy teplejší a širší. Tahem po stranách se zakusují do popruhů plastové či kovové přezky. Při delším provozu zkontrolujte, zda se nepovoluje suchý zip a zda přezky neškrábou o kůži. Rychlošněrování znáte spíš od běžecké obuvi. Na sandálech vypadá dobře a utahuje se jedním tahem, ale hůř se dolaďuje v místech, kde potřebujete jiné utažení.</p>'
          '<h2>Podrážka a stélka</h2>'
          '<p>Rozhoduje materiál, vzor a tvar. Pryžová podrážka s hlubšími lugy drží na mokré skále a blátě lépe než hladký EVA, který je zase lehčí. Mnohé modely kombinují oboje: měkká EVA mezipodešev pod nohou a pryž venku. Pokud sandál používáte i v horách, hledejte označení vlastní pryžové směsi (například Vibram u značek, které s ní pracují) a čitelný vzor na patě i špičce. U lehčích městských modelů si všímejte hlavně tvaru stélky: klenba má kopírovat vaši nohu, ne ji tlačit.</p>'
          '<p>Stélka bývá vyjímatelná a u některých značek tvarovaná. Pokud nosíte vlastní ortopedické či sportovní vložky, ověřte, že se do sandálu vejdou, a zvažte <a href="/vlozky-do-bot/">vložky do bot</a>. Pozor, výměna vložky může změnit objem a sandál bude těsnější. Vložku do sandálu zkoušejte vždy včetně nastavení pásků.</p>'
          '<h2>Vodní sandály a turistické sandály: rozdíl</h2>'
          '<p>Oba typy se obě nosí v létě, ale pro každý je důležitá jiná vlastnost. Vodní sandál musí rychle schnout a nesmí vsakovat vodu, takže má popruhy z nylonu nebo polyesteru a podrážku z pěny či pryže. Často ho znají vodáci. Turistický sandál bývá robustnější, má pevnější stélku a hlubší podrážku, ale vodu snáší také. U potoků a brodů se oba osvědčí a po vodě je neriskujete, jen vodní model se rychleji vysuší. Pro pobyt přímo ve vodě, třeba na kamenité pláži nebo při koupání, si prohlédněte i <a href="/obuv-do-vody/">obuv do vody</a> a <a href="/neoprenove-boty-a-ponozky/">neoprenové boty a ponožky</a>.</p>'
          '<p>Značky <a href="/znacka/teva/">Teva</a> a Chaco se do povědomí dostaly právě na vodáckých tocích, kdy byly sandály uzpůsobené pro brod a splav. <a href="/znacka/keen/">Keen</a> je znám uzavřenou gumovou špičkou, která chrání prsty. <a href="/znacka/salomon/">Salomon</a> a <a href="/znacka/merrell/">Merrell</a> přinášejí do sandálů zkušenosti z turistických bot. České a slovenské <a href="/znacka/kilpi/">Kilpi</a>, <a href="/znacka/hannah/">Hannah</a> a <a href="/znacka/alpine-pro/">Alpine Pro</a> nabízejí jednodušší modely pro dovolenou a městské cesty. Konkrétní modely a materiály porovnejte v popisech produktů.</p>'
          '<h2>Velikost a šířka</h2>'
          '<p>Sandál s pásky se nosí jinak než zavřená bota. Chodidlo nemá být ve špičce zavřené, ale také nemá přesahovat podrážku. Patu a prsty mějte před okrajem stélky alespoň malou rezervu, aby se při sestupu nesrážely o překážku. Velikosti obou nohou se často liší, proto zkoušejte oba sandály a večer, kdy je noha nejširší. Pokud jste na hranici dvou velikostí, vyberte podle délky chodidla a šířku dorovnejte pásky.</p>'
          '<p>Šířka sandálu je daná stélkou, ne pásky. Pásky se dají zatáhnout či povolit, ale pokud je stélka užší než vaše chodidlo, okraj chodidla přesahuje a tlačí. Někteří výrobci nabízejí širší varianty, jiní mají sandály tvarované pro užší noha. Řiďte se tabulkou výrobce a údajem o délce stélky ve vnitřní míře. Pokud si nejste jistí, přečtěte si zkušenosti ostatních zákazníků u konkrétního modelu. Pro hubené kotníky doporučujeme modely s pásky dotahovatelnými v několika bodech.</p>'
          '<h2>Ponožky se sandály</h2>'
          '<p>Kombinace ponožek se sandály má mezi turisty praktický důvod. Ponožka chrání před otěrem popruhů, hřeje při chladných ránech a zabraňuje tvorbě puchýřů při delší chůzi. Tenká sportovní ponožka z polyesteru nebo z <a href="/merino-ponozky/">merino vlny</a> funguje dobře, protože odvádí pot a rychle schne. Bavlněné ponožky se naopak nasají a při mokré chůzi způsobují otěry. Ponožky s odděleným palcem se nosí k sandálům s jedním pásem mezi prsty. Výběr ponožek najdete v kategorii <a href="/sportovni-ponozky/">sportovní ponožky</a>. Bosá noha je v sandálu příjemná, ale nezapomeňte na krém s ochranným faktorem a kontrolujte kůži pod popruhy.</p>'
          '<h2>Dětské trekové sandály</h2>'
          '<p>Děti rostou rychle, ale to neznamená kupovat sandály o dvě čísla větší. Příliš velký sandál vede k zakopávání a otlakům. Vyberte takový, kam se vejde palec s malou rezervou, a pásky nechte nastavitelné. Hodí se uzavřená špička, která chrání před kamením a kořeny, a lehká podrážka s dobrým vzorem. Pro děti jsou praktické rychlé zapínání suchým zipem a materiály, které snesou blato i vodu. Po každém letním výletu sandály propláchněte a dobře usušte. Dětskou obuv na delší túry najdete i mezi <a href="/barefoot-obuv/">barefoot obuví</a>, pokud preferujete minimální tlumení.</p>'
          '<h2>Na co se zaměřit při výběru</h2>'
          '<ul><li><strong>Účel.</strong> Kemp a město vyžadují jiný model než brod nebo strmý sestup.</li>'
          '<li><strong>Počet nastavitelných bodů.</strong> Víc pásků znamená přesnější fixaci, ale i víc míst, kde se mohou objevit otlaky.</li>'
          '<li><strong>Materiál popruhů.</strong> Syntetické popruhy schnou rychle a zapáchají méně než kožené, ale kůže hezky vypadá a časem se přizpůsobí noze.</li>'
          '<li><strong>Vzor podrážky.</strong> Na mokré skále a blátě rozhodují hlubší lugy a pryž.</li>'
          '<li><strong>Chráněné prsty.</strong> Uzavřená špička se hodí na kamenitý terén a pro děti.</li>'
          '<li><strong>Hmotnost.</strong> Při dlouhé chůzi hmotnost sandálu na noze znát je. Lehký model je pohodlnější, těžší trvanlivější.</li></ul>'
          '<h2>Péče a údržba</h2>'
          '<p>Po koupání či brodění sandály opláchněte čistou vodou, aby se z nich odstranil písek a soli. Pak je sušte na vzduchu, ne u radiátoru a ne na přímém slunci, protože teplo poškozuje lepené spoje a deformuje pěnu. Pach potu se dá odstranit jemným mýdlem a kartáčkem. Kovové části a suché zipy čistěte od zbytků trávy a bláta, jinak ztrácejí přilnavost. Praní v pračce výrobci většinou nedoporučují. Vždy se řiďte pokyny uvedenými u konkrétního modelu.</p>'
          '<h2>Časté chyby při koupi</h2>'
          '<ul><li>Zkoušení sandálů s příliš tlustou ponožkou nebo naopak na bosou nohu, pokud je pak nosíte jinak.</li>'
          '<li>Výběr podle vzhledu a opomenutí tvaru stélky a podrážky.</li>'
          '<li>Pásky dotažené příliš pevně na začátku. Po hodině chůze noha oteče a tlak narůstá.</li>'
          '<li>Použití městského sandálu na horské túry.</li>'
          '<li>Dětský sandál s růstovou rezervou o více než půl čísla.</li>'
          '<li>Sušení na slunci nebo na topení.</li></ul>'
          '<h2>Jak porovnávat nabídky</h2>'
          '<p>Stejný model se prodává ve více barvách, často za rozdílné ceny v různých obchodech. Podívejte se, zda jde o pánskou, dámskou nebo dětskou verzi, jaká je podrážka a zda se v popisu uvádí vnitřní délka stélky. Sandály se nehodí ke každé noze stejně, a proto vždy zkontrolujte podmínky vrácení zboží. Po rozkliknutí modelu uvidíte, které e-shopy sandály nabízejí, a objednávku dokončíte u vybraného z nich.</p>',
    faq=[
        ('Jaké trekové sandály vybrat na hory?', 'Hledejte modely s pevnou stélkou, pryžovou podrážkou s hlubším vzorem a třemi nastavitelnými pásky. Na náročný terén je stále lepší turistická bota.'),
        ('Jsou turistické sandály vhodné na vícedenní túry?', 'Na lehčí trasy po cestách a stezkách ano, hodně lidí je nosí na kempování. Na kamenité nebo strmé trasy raději volte uzavřenou obuv.'),
        ('Čím se liší vodní a turistické sandály?', 'Vodní rychle schnou a nevsakují vodu, turistické mají robustnější podrážku a stélku. Brod zvládnou oba typy.'),
        ('Jak poznat správnou velikost sandálů?', 'Chodidlo má končit těsně před okrajem stélky, pata sedí v prohlubni. Zkoušejte oba sandály a odpoledne, kdy je noha nejširší.'),
        ('Nosí se k trekovým sandálům ponožky?', 'Ano, zvlášť tenké sportovní ponožky z polyesteru nebo merina. Chrání před otěrem popruhů a odvádějí pot.'),
        ('Jaké sandály vybrat dítěti?', 'Takové s uzavřenou špičkou, rychlým zapínáním suchým zipem a lehkou podrážkou. Velikost bez velké rezervy, aby dítě nezakopávalo.'),
        ('Jak vyčistit a vysušit sandály?', 'Opláchněte je čistou vodou, vyčistěte kartáčkem a sušte na vzduchu mimo topení a přímé slunce. Teplo poškozuje lepení.'),
        ('Mají sandály širší nebo užší stélku?', 'Záleží na značce. Pásky upravují obvod, ale stélku nezměníte, takže si ověřte její šířku a zkoušejte oba kusy.'),
        ('Pomůže vložka do sandálů?', 'Vyjímatelná stélka umožňuje použít vlastní vložku. Zkontrolujte, že se i s ní pásky dají správně dotáhnout.'),
        ('Dají se sandály prát v pračce?', 'Většina výrobců ruční čištění doporučuje, protože pračka může poškodit lepení a pěnu. Řiďte se pokyny u konkrétního modelu.'),
    ])

# ------------------------------------------------------------------ cyklisticke-plastenky
NEW['cyklisticke-plastenky'] = dict(long=True,
    title='Pláštěnka na kolo – cyklistické pláštěnky a pončo',
    desc='Pláštěnka na kolo: cyklo pláštěnka vs. bunda do deště, kapuce, prodloužená záda, reflexní prvky, balení do kapsy i pončo. Nabídky obchodů.',
    intro='<p><strong>Pláštěnka na kolo</strong> je lehký vodotěsný svršek, který se obléká přes oblečení a chrání před deštěm při jízdě. Cyklopláštěnka se od běžné turistické liší střihem: delší záda přikrývají sedlo, rukávy sahají k zápěstí v poloze na řídítkách a kapuce se vejde pod helmu. Bývá i výrazně barevná a s reflexními prvky, aby vás řidiči za šera zahlédli.</p>'
          '<p>V kategorii najdete pláštěnky s kapucí, bundy do deště, pončo na kolo, ale i kalhoty a návleky. Nabízejí je značky <a href="/znacka/vaude/">Vaude</a>, <a href="/znacka/altura/">Altura</a>, <a href="/znacka/loap/">Loap</a>, <a href="/znacka/hannah/">Hannah</a>, <a href="/znacka/kilpi/">Kilpi</a>, <a href="/znacka/alpine-pro/">Alpine Pro</a> a <a href="/znacka/regatta/">Regatta</a>. U každého produktu uvidíte nabídky českých e-shopů. Obecnější pláštěnky na pěší výlety najdete v nadřazené kategorii <a href="/plastenky/">pláštěnky a pončo</a>.</p>',
    guide='<h2>Cyklo pláštěnka a bunda do deště: v čem je rozdíl</h2>'
          '<p>Obě kategorie chrání před deštěm, liší se v prioritách. Cyklo pláštěnka je jednoduchá vrstva, která se nosí přes oblečení a při nepřízni se vytahuje z kapsy nebo z brašny. Bývá levnější, lehčí a ve skladu zabírá málo místa. Prodyšnost ale nebývá vysoká, takže se v ní při vyšší intenzitě zpotíte. Bunda do deště je dražší, má membránu nebo prodyšnou vrstvu, kapsy a těsnější manžety. Hodí se na každodenní dojíždění či delší výlety, kde se déšť střídá se sluncem. Širší nabídku najdete v kategoriích <a href="/cyklisticke-bundy-a-vesty/">cyklistické bundy a vesty</a> a <a href="/nepromokave-bundy/">nepromokavé bundy</a>.</p>'
          '<p>Pro rekreační jízdu, dojíždění do práce a nečekanou přeháňku bohatě stačí pláštěnka. Při závodění, na dlouhých trasách a ve studeném počasí se vyplatí kvalitnější vrstva s membránou. Rozhodněte podle toho, jak často a jak daleko jezdíte. Dobrá pláštěnka je ta, kterou skutečně vozíte s sebou.</p>'
          '<h2>Střih pro jízdu na kole</h2>'
          '<p>Cyklistický střih se pozná při nasazení. Záda jsou delší než v běžné bundě a přikrývají hýždě, aby se nenamočilo sedlo ani spodní část zad při předklonu. Rukávy jsou prodloužené, protože ruka na řídítkách je natažená dopředu. Předek bývá kratší, aby se nehromadila látka na břiše. Kapuce se vejde přes cyklistickou helmu, nebo se dá stáhnout a uzavřít. Pokud je kapuce určená k nošení pod helmou, má menší objem a výrobce to v popisu uvádí. Kombinaci s helmou nevolte bez zkoušky, viz kategorie <a href="/cyklisticke-helmy/">cyklistické helmy</a>.</p>'
          + T(['Prvek', 'Co dělá', 'Na co si dát pozor'], [
              ['Prodloužená záda', 'kryje sedlo a spodek zad při předklonu', 'u městských střihů může chybět'],
              ['Kapuce přes helmu', 'chrání hlavu a krk bez sundání helmy', 'musí jít stáhnout, aby nebránila ve výhledu'],
              ['Větrání pod pažemi', 'odvádí vlhkost při jízdě do kopce', 'zip nebo síťovina, ne každý model je má'],
              ['Reflexní prvky', 'zvyšují viditelnost za šera', 'čím větší plocha, tím lepší'],
              ['Manžety a gumička', 'brání vtékání vody do rukávů', 'příliš těsná brzdí krevní oběh'],
              ['Zalepené švy', 'omezují prosakování v místech stehu', 'u levných modelů mohou chybět']]) +
          '<h2>Kapuce a výhled</h2>'
          '<p>Při jízdě je kapuce ožehavé místo. Příliš velká se nafoukne větrem a omezí výhled do stran, příliš malá nepřekryje helmu. Dobře řešená kapuce má stahovací šňůrku nebo suchý zip na zátylku a malý štítek, který odvádí vodu z obličeje. Při dopravním provozu je zorný úhel zásadní, proto kapuci vždy vyzkoušejte s hlavou otočenou na obě strany. Pokud pláštěnka kapuci nemá, hodí se čepice pod helmu nebo samostatná cyklistická kšiltovka. Pod helmou naopak funguje tenká čepice z merina či polyesteru.</p>'
          '<h2>Zadní prodloužení</h2>'
          '<p>Zadní prodloužení neboli „ocas“ chrání zadní část těla a pomáhá, aby sedlo zůstalo relativně suché. Některé modely mají delší záda zpevněná v dolní hraně, aby se nepřeklápěla, jiné používají tkanici pro přichycení za sedlo. Naopak pláštěnka příliš dlouhá může zachytávat v kolech nebo se tahat po zemi. Vyzkoušejte ji v sedě na kole, ne ve stoje. Ochrana před stříkající vodou z kola souvisí také s <a href="/cyklo-blatniky/">blatníky</a>, které zabrání většině mokrého bláta od zadního kola i na pláštěnku.</p>'
          '<h2>Viditelnost a reflexní prvky</h2>'
          '<p>Za deště a šera hrozí, že vás řidiči přehlédnou, protože je horší dohlednost a mokré brýle či okna. Pláštěnka by proto měla mít výraznou barvu, třeba žlutou, oranžovou nebo limetkovou, a reflexní pruhy na zádech, rukávech a pasu. Reflexní plochy odrážejí světlo reflektorů a jsou vidět zdálky. Důležité je také světlo na kole, ne jen reflexní prvky. Na jízdní kolo patří v noci přední a zadní <a href="/cyklo-svetla/">cyklo světla</a>. Doplňkem jsou <a href="/reflexni-vesty/">reflexní vesty</a>, které se nosí přes pláštěnku. Pláštěnka s reflexními prvky nenahrazuje povinné vybavení kola ani povinnost řidiče dbát opatrnosti.</p>'
          '<h2>Vodní sloupec a prodyšnost</h2>'
          '<p>Odolnost proti vodě se udává ve vodním sloupci v milimetrech podle zkoušky hydrostatickou hlavou. Čím vyšší číslo, tím déle látka vydrží tlak vody, a to je podstatné při jízdě, protože tělo na sedle tlačí a vítr tlačí déšť na hruď. Pro lehký déšť stačí nižší hodnoty, pro hodinovou plískanici a delší jízdu volte vyšší. Neexistuje jednotná hranice, od které je pláštěnka „nepromokavá“, a každý výrobce uvádí údaj v popisu. Hodnotu vždy porovnávejte u modelů s podobným určením. Důležité jsou i švy: zalepené švy výrazně omezují prosakování. Prodyšnost se uvádí zvlášť, a pokud chybí, počítejte s tím, že uvnitř bude vlhko.</p>'
          '<h2>Balení do kapsy a velikost</h2>'
          '<p>Cyklopláštěnka by se měla složit do malého balíčku a vejít do kapsy trika, brašny nebo batohu. Někteří výrobci přidávají sáček, do něhož se pláštěnka zasune, a stahovací očko na zavěšení. Skladné modely jsou ideální na dlouhé trasy, kde nevíte, jaké bude počasí. Při výběru velikosti počítejte s oblečením pod pláštěnkou, ale ne s nadměrným objemem. Přílišný objem se nafukuje větrem a zhoršuje aerodynamiku. Odložit pláštěnku můžete do <a href="/cyklisticke-batohy/">cyklistického batohu</a> nebo do <a href="/brasny-na-kolo/">brašen na kolo</a>.</p>'
          '<h2>Pončo na kolo</h2>'
          '<p>Pončo je širší plášť s kapucí, který se přehodí přes hlavu a roztáhne přes řídítka. Chrání i brašnu a bagáž, pod ním se dobře větrá, takže vás nezalije pot. Nevýhodou je větší plocha, kterou zachytává vítr, a hrozba, že se zachytí v kole nebo řetězu. Pončo se hodí na pomalejší jízdu městem, na tradiční dojíždění a na pěší cesty. Při rychlé sportovní jízdě a ve větru raději zvolte střihnutou pláštěnku. Pončo pro pěší výlety najdete v nadřazené kategorii <a href="/plastenky/">pláštěnky a pončo</a>.</p>'
          '<h2>Příslušenství do deště</h2>'
          '<ul><li><strong>Návleky na boty.</strong> Chrání boty a kotníky, zvláště při delší jízdě. Vyberte pro ně <a href="/navleky-na-boty/">návleky na boty</a>.</li>'
          '<li><strong>Nepromokavé ponožky.</strong> Alternativa k návlekům, viz <a href="/nepromokave-ponozky/">nepromokavé ponožky</a>.</li>'
          '<li><strong>Rukavice do deště.</strong> Mokré ruce rychle chladnou, proto stojí za zvážení.</li>'
          '<li><strong>Kalhoty nebo návleky na nohy.</strong> Hodí se při delších cestách do práce.</li>'
          '<li><strong>Brýle nebo kšiltovka.</strong> Chrání oči před kapkami, zejména při vyšší rychlosti.</li></ul>'
          '<h2>Časté chyby</h2>'
          '<ul><li>Volba nejlevnějšího modelu bez ohledu na střih. Kapuce či rukávy pak nesedí v poloze na kole.</li>'
          '<li>Příliš velká pláštěnka, která se nafukuje a zachytává.</li>'
          '<li>Tmavá barva bez reflexních prvků.</li>'
          '<li>Pláštěnka zabalená vlhká na dno brašny. Vyschne špatně a zapáchá.</li>'
          '<li>Zapomenuté světlo na kole, protože „pláštěnka je přece reflexní“.</li>'
          '<li>Pláštěnka bez větrání při náročné jízdě do kopce.</li></ul>'
          '<h2>Péče a údržba</h2>'
          '<p>Cyklistická pláštěnka se rychle opotřebovává na místech, kde se otírá o sedlo, brašnu nebo batoh, proto po delší sezoně zkontrolujte záda a lokty. Poškozené místo lze zalepit speciální opravnou páskou. Po použití pláštěnku rozložte a nechte vyschnout, pak ji teprve složte. Většina modelů se myje ručně ve vlažné vodě s jemným mýdlem, bez aviváže a bez žehlení. Teplo a chemie poškodí povrchovou úpravu i lepené švy. Reflexní potisk drhnutí nesnáší. Hodnoty a postup péče najdete na štítku a v popisu konkrétního produktu.</p>'
          '<h2>Kdy pláštěnku vyměnit</h2>'
          '<p>Pláštěnka, která při první dešťové jízdě propouští u švů, na ramenou nebo v zadní části, už svou práci neplní. Stejně tak ztvrdlý a zlomený povrch, odlupující se potisk či rozpadající se reflexní pruhy. Nová vrstva je kupodivu často levnější než nachlazení po deštivé cestě, a hlavně lépe viditelná.</p>'
          '<h2>Jak porovnávat nabídky</h2>'
          '<p>Při srovnání sledujte střih (cyklo, běžný), délku zad, typ kapuce, reflexní prvky, materiál a velikost po složení. Stejný model se prodává ve více barvách a velikostech a v různých obchodech za odlišné ceny. Detail produktu ukáže srovnání nabídek obchodů a odkaz, přes který objednávku dokončíte přímo u prodejce.</p>',
    faq=[
        ('Jaká pláštěnka na kolo je nejlepší?', 'Taková, která má cyklistický střih s delšími zády, kapuci přes helmu, reflexní prvky a vejde se do kapsy či brašny. Podle délky tras vyberte i prodyšnost.'),
        ('Čím se liší cyklo pláštěnka od bundy do deště?', 'Pláštěnka je lehčí a skladnější, ale méně prodyšná. Bunda s membránou je dražší a lépe odvádí vlhkost při náročné jízdě.'),
        ('Musí mít pláštěnka na kolo reflexní prvky?', 'Zákon to u pláštěnky neurčuje, ale za deště a šera zvyšují viditelnost. Vyberte výraznou barvu a reflexní pruhy.'),
        ('Vejde se kapuce přes cyklohelmu?', 'U cyklistických modelů ano, bývají větší a stahují se. Vyzkoušejte ji s helmou na hlavě a zkontrolujte výhled do stran.'),
        ('Proč mají cyklopláštěnky delší záda?', 'Aby kryla sedlo a spodní část zad v předklonu. Rukávy jsou prodloužené kvůli poloze rukou na řídítkách.'),
        ('Je lepší pončo, nebo pláštěnka na kolo?', 'Pončo lépe větrá a přikryje i řídítka, ale zachytává vítr. Pro rychlejší jízdu se hodí střihnutá pláštěnka.'),
        ('Co znamená vodní sloupec u pláštěnky?', 'Je to míra odolnosti látky proti tlaku vody v milimetrech. Vyšší hodnota obvykle znamená delší ochranu, ale zahrnuje i kvalitu švů.'),
        ('Jak se pláštěnka na kolo skladuje?', 'Nejdřív ji vysušte, pak složte do sáčku nebo kapsy. Vlhká zabalená pláštěnka zapáchá a materiál stárne.'),
        ('Dá se pláštěnka prát v pračce?', 'Většinou jen ručně ve vlažné vodě s jemným mýdlem. Řiďte se štítkem, teplo a aviváž poškozují lepené švy.'),
        ('Jak poznat správnou velikost?', 'Pláštěnka má sedět přes oblečení, ale nesmí se nafukovat. V sedle na kole zkontrolujte délku zad a rukávů.'),
    ])

# ------------------------------------------------------------------ nepromokave-batohy
NEW['nepromokave-batohy'] = dict(long=True,
    title='Nepromokavý batoh – voděodolné a vodotěsné batohy',
    desc='Nepromokavý batoh: roll-top, svařované švy, PVC, TPU a PU, rozdíl mezi voděodolným a vodotěsným, IPX i pláštěnka na batoh. Srovnání obchodů.',
    intro='<p><strong>Nepromokavý batoh</strong> chrání obsah před deštěm, mlhou a rozstřikem, nebo dokonce před krátkým ponořením. Takové batohy mají svařované nebo zalepené švy, povrchovou vrstvu z PVC, TPU či polyuretanu a často uzávěr roll-top. Hodí se na kolo, vodu, hory i na každodenní cesty městem, kde nechcete, aby se notebook, svačina nebo spací pytel potopily. Vybírat můžete podle objemu, uzávěru a materiálu.</p>'
          '<p>V kategorii najdete batohy od značek <a href="/znacka/ortlieb/">Ortlieb</a>, <a href="/znacka/sea-to-summit/">Sea to Summit</a>, <a href="/znacka/deuter/">Deuter</a>, <a href="/znacka/osprey/">Osprey</a>, <a href="/znacka/vaude/">Vaude</a>, <a href="/znacka/jack-wolfskin/">Jack Wolfskin</a> a dalších, od drobných modelů po objemné cestovní kusy. U každého produktu uvidíte nabídky českých e-shopů. Širší výběr je v nadřazené kategorii <a href="/batohy/">batohy</a>.</p>',
    guide='<h2>Voděodolný a vodotěsný batoh: v čem je rozdíl</h2>'
          '<p>Slova „voděodolný“ a „vodotěsný“ se v obchodech míchají, přitom označují dva různé stupně ochrany. Voděodolný batoh zvládne déšť a rozstřik, ale při delším dešti nebo ponoření voda proniká švy, zipy či otvorem. Vodotěsný batoh má uzavřené švy a uzávěr, který voda neprojde ani při krátkém ponoření, pokud ho správně zavřete. U batohů není „nepromokavý“ chráněný termín, výrobce si úroveň ochrany stanovuje sám. Proto se vždy podívejte do popisu, jak byl model testován a co přesně slibuje.</p>'
          + T(['Označení', 'Co obvykle znamená', 'Hodí se na'], [
              ['Voděodolný', 'povrchová úprava, krátký déšť a rozstřik', 'městský provoz, drobné přeháňky'],
              ['Nepromokavý', 'potah, zalepené švy, déšť i delší mokro', 'turistika, kolo, dojíždění'],
              ['Vodotěsný (roll-top)', 'svařované švy a rolovací uzávěr', 'voda, kajak, kolo za každého počasí'],
              ['Ponorný (IPX7 a více)', 'zkouška ponořením podle výrobce', 'sporty na vodě, cestování se zařízením']]) +
          '<h2>Roll-top: jak funguje</h2>'
          '<p>Roll-top je uzávěr bez zipu. Horní okraj vaku se několikrát přeloží dolů a uzavře přezkou. Voda tak nemá štěrbinu, kterou by mohla vniknout, a ochrana stojí na přehnutí látky. Aby těsnění fungovalo, je potřeba okraj přeložit alespoň třikrát a poctivě přitlačit; výrobci obvykle uvádějí v návodu přesný počet převinutí. Při jedné nebo dvou otočkách se roll-top neuzavře spolehlivě. Uzávěr neumožňuje rychlý přístup, jelikož musíte pokaždé rozvinout a znovu poskládat, a to je nevýhoda při časté práci s věcmi. Pro dlouhé cesty a vodáky, kde se do batohu nechodí tak často, je ideální. Roll-top vyžaduje ke koupi také tvar, který se po zabalení nenapíná.</p>'
          '<h2>Zip svařovaný, nebo šitý</h2>'
          '<p>Šitý šev vzniká stehy, které prorazí látku, a v dírkách voda proniká. Proto se šité švy zalepují páskou, jejíž kvalita rozhoduje o odolnosti. Svařovaný šev vzniká spojením povrchových vrstev teplem nebo vysokou frekvencí a obvykle nemá otvory, takže je spolehlivější. Svařují se materiály potažené PVC či TPU, naopak běžný nylon bez potahu se svařit nedá. Svařované batohy bývají tužší a těžší. U zipů je to podobné: klasický zip není vodotěsný ani s přelepkou. Vodotěsné zipy mají pogumovanou konstrukci a vyžadují více síly při zavírání. Bývají na kapsách či hlavním otvoru a výrobce je výslovně označí. Běžný zip na kapse bývá nejslabším místem celého batohu.</p>'
          '<h2>IPX a vodní sloupec</h2>'
          '<p>Stupnice IPX označuje odolnost proti vodě podle mezinárodní normy. Stupeň IPX4 znamená odolnost proti stříkající vodě, IPX7 se uvádí pro ponoření do hloubky přibližně jednoho metru po dobu třiceti minut a IPX8 pro delší nebo hlubší ponoření, jejíž podmínky stanovuje výrobce. Číslo se vztahuje k testu za laboratorních podmínek, ne k běžnému používání. U batohů se jím označují hlavně vaky s roll-topem, který musí být správně uzavřený. Jinou veličinou je vodní sloupec v milimetrech, který se používá u textilií a udává tlak, který látka vydrží. U potažených materiálů dosahuje vysokých hodnot, ale celkovou nepropustnost určují především švy a uzávěr, ne samotná látka. Proto nesrovnávejte jen číslo, ale celý návrh batohu.</p>'
          '<h2>Materiály: PU, PVC a TPU</h2>'
          + T(['Materiál', 'Vlastnosti', 'Na co dát pozor'], [
              ['PU (polyuretan)', 'lehký povlak na nylonu nebo polyesteru, pružný', 'časem stárne a může se odlupovat'],
              ['PVC', 'pevná, robustní tkanina s povlakem, svařovatelná', 'těžší, hůř se skládá na zimě'],
              ['TPU', 'lehčí a pružnější než PVC, svařovatelný', 'dražší, citlivý na ostré hrany'],
              ['Nylon s DWR úpravou', 'rychle schne, odpuzuje vodu', 'ochrana časem slábne, nutno obnovit']]) +
          '<p>PU povlak se nanáší na vnitřní stranu látky a vytváří vodní bariéru, ale po letech může hydrolyzovat a odlupovat se, zvlášť při dlouhém skladování ve vlhku. PVC tkanina vydrží hodně, ale je tužší a těžší, takže se používá hlavně u vodáckých vaků a kolových brašen. TPU je moderní náhrada, lehčí a flexibilnější, také ho lze svařovat. DWR je povrchová úprava, která způsobuje, že se voda na tkanině koule, ale po čase a praní se ztrácí a je ji potřeba obnovit. Přesné složení najdete v popisu produktu.</p>'
          '<h2>Pláštěnka na batoh jako alternativa</h2>'
          '<p>Nepromokavý batoh není jediné řešení. Pokud už máte batoh, který vám vyhovuje, může stačit pláštěnka na batoh (raincover). Je to pružný návlek s elastickým lemem, který se natáhne přes celý batoh. Je lehčí a levnější, zabírá minimum místa a je rychlé na nasazení. Vychází ale z podstaty, že nechrání záda batohu přiléhající k tělu a při silném větru či provazci může sklouznout. Dobrá je i kombinace: vodotěsný vak uvnitř batohu pro citlivé věci (spacák, elektronika) a pláštěnka venku pro zbytek. Pláštěnky pro člověka najdete v kategorii <a href="/plastenky/">pláštěnky a pončo</a>. Pro běžce a na dlouhé trasy se hodí i <a href="/nepromokave-vaky/">nepromokavé vaky</a>, které uvnitř batohu oddělí důležité věci.</p>'
          '<h2>Typy nepromokavých batohů</h2>'
          '<ul><li><strong>Roll-top batohy.</strong> Plně vodotěsné, vhodné na kolo, vodu a hory. Přístup shora.</li>'
          '<li><strong>Turistické batohy s potahem.</strong> Mají nosný systém a nepromokavou látku, hodí se pro vícedenní trasy. Další modely najdete v <a href="/turisticke-batohy/">turistických batozích</a>.</li>'
          '<li><strong>Městské batohy s vodotěsnou úpravou.</strong> Dojíždění s notebookem. Podívejte se i na <a href="/mestske-batohy/">městské batohy</a> a <a href="/batohy-na-notebook/">batohy na notebook</a>.</li>'
          '<li><strong>Cyklistické batohy a brašny.</strong> Přímo uzpůsobené jízdě na kole, viz <a href="/cyklisticke-batohy/">cyklistické batohy</a> a <a href="/brasny-na-kolo/">brašny na kolo</a>.</li>'
          '<li><strong>Vaky a tubusy.</strong> Bez nosného systému, ideální k oddělení věcí a jako náhrada celého batohu při jednodenním výletu.</li></ul>'
          '<h2>Nosný systém a pohodlí</h2>'
          '<p>Vodotěsnost je jedna věc, pohodlí druhá. Nepromokavý batoh s tuhým materiálem může být nepohodlný, pokud nemá polstrovaná záda, bederní pás a upravitelné ramenní popruhy. Zádový systém ovlivňuje větrání, což je s uzavřeným potahem problém, protože pot nemá kudy odcházet. Pokud nosíte těžší náklad, hledejte pás kolem pasu, který přenese zátěž z ramen na boky. Velikost zad vybírejte podle délky trupu a objem podle účelu. Pro jednodenní výlet postačí menší objem, na vícedenní túru či cestování volte větší. Při kratší cestě do práce či školy vás potěší batoh s prostorem pro notebook a vnitřními kapsami.</p>'
          '<h2>Zip, kapsy a detaily</h2>'
          '<p>Při srovnání modelů sledujte, kde končí ochrana. Hlavní prostor může být dokonale utěsněný, ale boční kapsa se obvykle zavírá obyčejným zipem. Do ní patří věci, kterým voda neublíží. Užitečné jsou i poutka pro uchycení karabin, upevnění na kolo nebo na loď, reflexní prvky, popruh na hrudi a vnitřní kapsa pro hydrovak, pokud je potřebujete. Pozor na příliš složité uzávěry: čím víc zipů a kapes, tím víc míst, kudy může voda proniknout.</p>'
          '<h2>Jak batoh balit, aby věci zůstaly suché</h2>'
          '<ul><li>Citlivé věci (elektronika, spacák, oblečení na přespání) dejte do vnitřních vaků nebo sáčků, i když je batoh vodotěsný.</li>'
          '<li>Roll-top přeložte alespoň třikrát a ověřte, že se okraj nepřehnul nerovně.</li>'
          '<li>Naplněný batoh nikdy nezavírejte násilím, přepětí poškodí švy.</li>'
          '<li>Při dlouhém dešti dejte věci, které nesmí zmoknout, doprostřed, ne ke stěně.</li>'
          '<li>Nepromokavý batoh drží vodu i uvnitř. Pokud se do něj dostane vlhkost zvenku, špatně schne, proto ho po dešti vyvětrejte.</li></ul>'
          '<h2>Péče a údržba</h2>'
          '<p>Po použití batoh vyprázdněte, vytřepejte a nechte uschnout rozložený a otevřený mimo topení a přímé slunce. Vodotěsný potah čistěte vlhkým hadříkem a jemným mýdlem, ne agresivní chemií. Svařované švy kontrolujte, zda se neodlupují, a při poškození je opravte lepicí páskou nebo opravnou sadou, kterou výrobce doporučuje. Úpravu DWR u nylonových modelů obnovte impregnací vhodnou pro daný materiál. Při skladování nenechávejte batoh sbalený ve vlhku. Dodržujte pokyny na štítku a v návodu.</p>'
          '<h2>Časté chyby při koupi</h2>'
          '<ul><li>Spoléhání na slovo „nepromokavý“ bez ověření švů a uzávěru.</li>'
          '<li>Roll-top zavřený jen jednou otočkou.</li>'
          '<li>Předpoklad, že vodotěsný batoh unese libovolnou zátěž bez nosného systému.</li>'
          '<li>Vodotěsný hlavní prostor, ale citlivé věci v boční kapse s běžným zipem.</li>'
          '<li>Zapomenuté vnitřní vaky na elektroniku.</li>'
          '<li>Příliš velký objem. Poloprázdný batoh se hůř balí a ochrana před vodou klesá.</li></ul>'
          '<h2>Jak porovnávat nabídky</h2>'
          '<p>Sledujte uzávěr (roll-top, zip), způsob spojení švů (svařené, zalepené), materiál potahu, objem a nosný systém. U vodotěsnosti hledejte údaj výrobce o zkoušce nebo třídě IPX a pokyny pro uzavření. Stejný batoh se prodává ve více barvách a obchodech, často za rozdílné ceny. U každého batohu najdete přehled obchodů, které ho mají v nabídce, a koupi uzavřete na stránce vybraného e-shopu.</p>',
    faq=[
        ('Jaký nepromokavý batoh vybrat?', 'Podle účelu. Na vodu a kolo roll-top se svařovanými švy, na turistiku batoh s nosným systémem a potahem, do města model s ochranou notebooku.'),
        ('Čím se liší voděodolný a vodotěsný batoh?', 'Voděodolný zvládne déšť a rozstřik. Vodotěsný má utěsněné švy a uzávěr a vydrží i krátké ponoření, pokud je správně zavřený.'),
        ('Co je roll-top uzávěr?', 'Rolovací uzávěr bez zipu, kdy se okraj vaku několikrát přehne a zajistí přezkou. Obvykle se doporučuje přehnout okraj alespoň třikrát.'),
        ('Je svařovaný šev lepší než šitý?', 'Obvykle ano, protože v něm nejsou dírky po stehu. Šité švy se musí zalepit páskou, jejíž kvalita rozhoduje.'),
        ('Co znamená IPX7 u batohu?', 'Zkoušku ponořením zhruba do jednoho metru na třicet minut. Platí za testovacích podmínek a jen při správně zavřeném uzávěru.'),
        ('Jaký materiál je nejlepší, PU, PVC, nebo TPU?', 'PVC je odolné, ale těžší, TPU lehčí a pružnější, PU nejlehčí, ale časem stárne. Záleží na účelu a rozpočtu.'),
        ('Stačí pláštěnka na batoh?', 'Na déšť většinou ano, je lehká a skladná. Nechrání záda batohu u těla a při větru může sklouznout, citlivé věci proto dejte do vaků.'),
        ('Dá se nepromokavý batoh prát?', 'Čistěte ho vlhkým hadříkem a jemným mýdlem, pračku výrobci obvykle nedoporučují. Řiďte se štítkem a návodem.'),
        ('Musím do nepromokavého batohu dávat věci ještě do sáčků?', 'U elektroniky a spacáku je to dobrá pojistka. Vodotěsnost je nejslabší u zipů kapes a špatně zavřeného uzávěru.'),
        ('Hodí se nepromokavý batoh na každodenní nošení?', 'Ano, pokud má pohodlná záda a polstrování. Roll-top se hůř otevírá, proto do města často volí varianty se zipem a ochranným potahem.'),
    ])
