"""Guides wave 6a (2026-12-24): pravidla-squashe, co-je-padel.

Sources used for the facts:
- Squash: World Squash, Rules of Singles Squash 2025 (in force from 1 September 2025; rules 2 scoring, 4 warm-up,
  5 serve, 6 play, 7 intervals, 8 interference, 9 ball hitting a player); court 9750 x 6400 mm, ball dots: Wikipedia "Squash (sport)".
- Padel: Wikipedia "Padel (sport)" (court 20 x 10 m, net 88 / 92 cm, walls 3-4 m, serve, walls, golden point, Corcuera 1969).
Search volume (CZ, stored Marketing Miner data): squash pravidla 780, pravidla squash 750, jak se hraje squash 190,
co je padel 600, jak se hraje padel 230."""
from texty_vlna1a import T

GUIDES = {}

# ---------------------------------------------------------------- pravidla-squashe
BALLS = T(['Tečka', 'Rychlost', 'Odskok', 'Pro koho'], [
    ['Dvě žluté', 'Velmi pomalý', 'Velmi nízký', 'Zkušení hráči, soutěžní standard'],
    ['Jedna žlutá', 'Pomalý', 'Nízký', 'Pokročilí'],
    ['Zelená', 'Střední', 'Střední', 'Mírně pokročilí'],
    ['Červená', 'Střední', 'Vysoký', 'Rekreační hráči'],
    ['Modrá', 'Rychlý', 'Velmi vysoký', 'Začátečníci a děti'],
])
CALLS = T(['Hlášení', 'Co znamená'], [
    ['Fault', 'Chybné podání, bod získává přijímající'],
    ['Down', 'Míček trefil plechový pás nebo zem dřív než přední stěnu'],
    ['Out', 'Míček dopadl na horní outovou čáru nebo nad ni'],
    ['Not up', 'Hráč zahrál míček až po druhém dopadu nebo ho netrefil správně'],
    ['Hand out', 'Podání přechází na soupeře'],
    ['Let', 'Výměna se opakuje'],
    ['Stroke', 'Bod pro hráče, kterému soupeř bránil v úderu'],
])

GUIDES['pravidla-squashe'] = dict(
    name='Pravidla squashe',
    h1='Pravidla squashe: počítání bodů, podání, let a stroke',
    seo_title='Squash pravidla: jak se hraje, body, podání a let',
    seo_desc='Pravidla squashe srozumitelně: jak se počítají body do 11, kdy je podání dobré, co je let a stroke, který míček zvolit a co si vzít na první hodinu na kurtu.',
    intro_html=(
        '<p><strong>Jak se hraje squash?</strong> Dva hráči stojí na stejném kurtu a střídavě odpalují míček o přední stěnu. Míček smí před úderem jednou dopadnout na zem a cestou se může odrazit i od bočních a zadní stěny. '
        'Kdo výměnu vyhraje, má bod a další podání, ať předtím podával kdokoli. Set se hraje do 11 bodů, za stavu 10:10 se pokračuje do rozdílu dvou bodů. Zápas má obvykle nejvýš pět setů a vyhrává ten, kdo jako první získá tři.</p>'
        '<p>Níže najdete rozměry kurtu, pravidla podání, vysvětlení pojmů let a stroke, výběr míčku podle barvy tečky a časté chyby nováčků. Vycházíme z Pravidel squashe pro dvouhru, která vydává světová federace World Squash, ve znění platném od 1. září 2025.</p>'
    ),
    sections=[
        dict(h2='Kurt: co znamenají čáry na stěnách a na zemi',
             html=(
                 '<p>Kurt pro dvouhru je 9,75 m dlouhý a 6,4 m široký. Čáry vypadají na první pohled složitě, ve hře ale většinou řešíte jen dvě: horní a dolní hranici na přední stěně.</p>'
                 '<ul><li><strong>Plechový pás (tin)</strong> je dole na přední stěně. Když ho míček zasáhne, výměna končí. Poznáte to i podle dutého zvuku.</li>'
                 '<li><strong>Čára podání (service line)</strong> vede vodorovně přes přední stěnu. Důležitá je jen při podání.</li>'
                 '<li><strong>Outová čára</strong> ohraničuje hrací plochu nahoře a po bočních stěnách se svažuje dozadu. Míček, který dopadne na ni nebo nad ni, je venku.</li>'
                 '<li><strong>Příčná a středová čára na zemi</strong> dělí zadní část kurtu na dvě čtvrtiny. Rozhodují jen o tom, kam musí dopadnout podání.</li>'
                 '<li><strong>Čtverce pro podání</strong> jsou po stranách u příčné čáry.</li></ul>'
                 '<p>Místu, kde se protínají čáry na zemi, se říká „téčko“. Odtud máte všude nejblíž, a proto se tam zkušení hráči po každém úderu vracejí. Čáry na zemi během výměny nemají žádný vliv, můžete hrát odkudkoli.</p>'
             )),
        dict(h2='Počítání bodů: do 11 a bod získá každý',
             html=(
                 '<p>Dnes se používá systém, kterému se říká PAR (point-a-rally). Každá výměna znamená bod, i když jste zrovna nepodávali. Ve starších návodech najdete počítání do 9, kde mohl bodovat jen podávající hráč. V rekreačním klubu na něj ještě můžete narazit, současná pravidla ale znají jen první variantu.</p>'
                 '<ol><li>Vítěz výměny získává 1 bod a podává.</li><li>Set končí, když někdo dosáhne 11 bodů.</li>'
                 '<li>Za stavu 10:10 se hraje dál, dokud jeden z hráčů nevede o dva body, tedy třeba 12:10 nebo 15:13.</li>'
                 '<li>Zápas se běžně hraje na tři vítězné sety, pravidla připouštějí i kratší verzi na dva.</li></ol>'
                 '<p>Mezi sety mají hráči nejvýš dvě minuty na odpočinek. Pokud máte kurt zaplacený na hodinu, bývá praktické hrát prostě sety za sebou a počítat, kolik jich kdo vyhrál.</p>'
             )),
        dict(h2='Podání: kdy je dobré a kdy je to chyba',
             html=(
                 '<p>Kdo začne, rozhodne roztočení rakety. Vítěz si vybere stranu a pak ji při každém dalším vlastním podání střídá: zprava, zleva, zprava. Jakmile podání ztratí a znovu získá, stranu si vybírá znovu.</p>'
                 '<p>Podání je v pořádku, když platí všechno z tohoto seznamu:</p>'
                 '<ul><li>aspoň jednou nohou stojíte uvnitř čtverce pro podání a nedotýkáte se jí čáry,</li>'
                 '<li>míček si nadhodíte a trefíte ho dřív, než se dotkne čehokoli jiného,</li>'
                 '<li>míček letí rovnou na přední stěnu a zasáhne ji mezi čárou podání a horní outovou čárou,</li>'
                 '<li>potom dopadne do protější zadní čtvrtiny kurtu, pokud ho soupeř nezahraje rovnou ze vzduchu.</li></ul>'
                 '<p>Pozor na rozdíl proti tenisu: <strong>druhý pokus neexistuje</strong>. Chybné podání znamená bod pro soupeře. Chybou je i zásah samotné čáry. Když si míček jen nadhodíte a po raketě nesáhnete, o podání nejde a můžete začít znovu.</p>'
                 '<p>Začátečníkům se vyplatí jednoduché vysoké podání. Míček pošlete vysoko na přední stěnu tak, aby spadl do zadního rohu blízko boční stěny. Není rychlé, ale vrací se těžko.</p>'
             )),
        dict(h2='Průběh výměny: co smíte a co už ne',
             html=(
                 '<p>Váš úder je správný, když míček zasáhnete dřív, než podruhé dopadne na zem, a on pak doletí na přední stěnu nad plechový pás a pod outovou čáru. Cestou k ní se může odrazit od boční nebo zadní stěny. Nesmí ale předtím spadnout na zem.</p>'
                 '<p>Hrát ze vzduchu, tedy volejem, je dovolené vždycky, i při příjmu podání. Pokud jste při úderu minuli a stihnete to ještě jednou před druhým dopadem, můžete pokračovat.</p>'
                 '<p>V zápase s rozhodčím uslyšíte anglická hlášení. Tohle jsou ta nejčastější:</p>' + CALLS
             )),
        dict(h2='Let a stroke: když si hráči překážejí',
             html=(
                 '<p>Na jednom kurtu se dva lidé s raketami občas potkají. Pravidla proto chtějí, aby hráč po svém úderu udělal všechno pro to, aby uvolnil prostor. Soupeř musí na míček vidět, mít k němu přístup, mít místo na rozumný nápřah a moct zahrát na kteroukoli část přední stěny.</p>'
                 '<p>Pokud to neplatí, hráč na řadě přestane hrát a řekne „let, prosím“. Jsou tři možnosti:</p>'
                 '<ul><li><strong>Let:</strong> soupeř překážel, ale snažil se uhnout a vy byste míček stihli. Výměna se opakuje a podává stejný hráč ze stejného čtverce.</li>'
                 '<li><strong>Stroke:</strong> soupeř vám stál v cestě při nápřahu nebo blokoval jasnou vítěznou ránu. Bod je váš.</li>'
                 '<li><strong>Bez letu:</strong> k míčku byste se nedostali ani bez překážení, nebo bylo překážení minimální. Bod získává soupeř.</li></ul>'
                 '<p>V rekreační hře bez rozhodčího doporučujeme jednoduchou zásadu: <strong>když máte strach, že soupeře trefíte raketou nebo míčkem, nehrajte</strong>. Zastavte výměnu a dejte let. Jeden zopakovaný míček nikoho nemrzí, rozseknuté obočí ano.</p>'
             )),
        dict(h2='Který míček vybrat: barevné tečky',
             html=(
                 '<p>Squashový míček skáče málo a schválně. Barevná tečka říká, jak rychlý je a jak vysoko se odráží:</p>' + BALLS +
                 '<p>Nejčastější chyba nováčků je koupit si míček se dvěma žlutými tečkami, protože „s ním hrají profíci“. Ten se ale musí pořádně zahřát prudkými údery. Když to nezvládnete, zůstane studený, skoro neskáče a výměny končí po dvou ranách. Pro první hodiny berte modrou nebo červenou tečku.</p>'
                 '<p>Proto se také před zápasem rozehrává: pravidla dávají hráčům na společné zahřátí míčku nejvýš čtyři minuty a v polovině si mění strany. Vybavení porovnáte v kategorii <a href="/squash/">squash</a>.</p>'
             ), cat='squash', n=4),
        dict(h2='Co si vzít na první hodinu',
             html=(
                 '<ul><li><strong>Raketu.</strong> Na zkoušku stačí půjčená z recepce. Kupovat má smysl, až vás hra chytne.</li>'
                 '<li><strong>Sálové boty.</strong> Do kurtu patří obuv se světlou nebo nešpinivou podrážkou a dobrým bočním držením. Běžecké boty jsou vysoké a při prudkém zastavení se v nich snadno podvrtne kotník. Vhodné modely najdete mezi <a href="/salova-obuv/">sálovou a halovou obuví</a>.</li>'
                 '<li><strong>Ochranné brýle.</strong> Míček je malý a vejde se přesně do očního důlku. Běžné dioptrické nebo sluneční brýle nechrání, hledejte model určený na raketové sporty.</li>'
                 '<li><strong>Ručník, pití a <a href="/potitka/">potítko</a>.</strong> Squash je intenzivní a mokrá rukojeť klouže. Kapky potu na podlaze hned utřete, jsou nebezpečné pro oba.</li></ul>'
                 '<p>Přijďte o deset minut dřív a zahřejte si hlavně kotníky, lýtka, třísla a ramena. Hra se skládá z krátkých sprintů, prudkých zastavení a hlubokých výpadů.</p>'
             ), cat='salova-obuv', n=4),
        dict(h2='Pět chyb, které dělá skoro každý začátečník',
             html=(
                 '<ol><li><strong>Stojí za soupeřem u zadní stěny.</strong> Po úderu se vracejte na „téčko“, jinak na krátký míček nedoběhnete.</li>'
                 '<li><strong>Sleduje jen přední stěnu.</strong> Otočte hlavu a dívejte se na soupeře, když hraje za vámi. Získáte čas a uhnete ráně.</li>'
                 '<li><strong>Mlátí do míčku vší silou.</strong> Úder podél boční stěny do zadního rohu je účinnější než rána doprostřed kurtu, odkud má soupeř všechno blízko.</li>'
                 '<li><strong>Drží raketu dole.</strong> S raketou připravenou ve výšce hrudníku stihnete nápřah i v rychlé výměně.</li>'
                 '<li><strong>Hraje přes překážejícího soupeře.</strong> Žádost o let není slabost, ale běžná součást hry.</li></ol>'
                 '<p>Na začátek stačí jedno cvičení: snažte se zahrát deset míčků za sebou podél stejné boční stěny. Naučí vás to přesnost i postavení k míčku a zvládnete ho i sami.</p>'
             )),
        dict(h2='Squash, badminton, nebo padel?',
             html=(
                 '<p>Squash je z těchto tří her fyzicky nejhustší a stačí na něj dva lidé. Nevadí počasí ani zima, zato potřebujete zdravá kolena a záda. <a href="/badminton/">Badminton</a> má síť mezi hráči, takže odpadá riziko srážky, a hodí se i pro páry s rozdílnou úrovní. '
                 'Padel se hraje ve čtyřech, výměny jsou delší a naučíte se ho nejrychleji. Podrobně ho popisujeme v článku <a href="/co-je-padel/">co je padel a jak se hraje</a>.</p>'
                 '<p>Jestli jste delší dobu nesportovali nebo se léčíte se srdcem, poraďte se před prvním squashem s lékařem. Tepová frekvence při něm rychle roste a mezi výměnami moc neklesá.</p>'
             ), cat='badminton', n=4),
    ],
    faq=[
        ('Do kolika se hraje squash?', '<p>Set se hraje do 11 bodů. Za stavu 10:10 pokračuje, dokud jeden hráč nevede o dva body. Zápas se obvykle hraje na tři vítězné sety.</p>'),
        ('Kdo získá bod, když podával soupeř?', '<p>Vždy vítěz výměny, bez ohledu na to, kdo podával. Zároveň získává právo dalšího podání.</p>'),
        ('Kolik pokusů má hráč na podání?', '<p>Jen jeden. Na rozdíl od tenisu druhé podání není a chyba znamená bod pro soupeře.</p>'),
        ('Může míček dopadnout na zem dvakrát?', '<p>Ne. Musíte ho zahrát nejpozději po prvním dopadu. Odrazy od stěn se do toho nepočítají.</p>'),
        ('Jaký je rozdíl mezi letem a strokem?', '<p>Let znamená opakování výměny. Stroke je přímý bod pro hráče, kterému soupeř zabránil v úderu nebo v jasné vítězné ráně.</p>'),
        ('Jaký míček je nejlepší pro začátečníky?', '<p>S modrou nebo červenou tečkou. Skáče výš a nemusíte ho tolik zahřívat. Dvě žluté tečky jsou pro zkušené hráče.</p>'),
        ('Dá se squash hrát ve čtyřech?', '<p>Čtyřhra existuje a má vlastní pravidla. Na běžném kurtu pro dvouhru je ale málo místa a mezi rekreačními hráči hrozí zranění.</p>'),
        ('Jak dlouho trvá zápas?', '<p>Záleží na úrovni hráčů. Rekreační dvojice běžně stihne za hodinu na kurtu i s rozehráním několik setů.</p>'),
    ],
    cats=['squash', 'badminton'],
    updated='2026-12-24',
)

# ---------------------------------------------------------------- co-je-padel
CMP = T(['', 'Padel', 'Tenis', 'Squash'], [
    ['Počet hráčů', 'Téměř vždy 4', '2 nebo 4', '2'],
    ['Kurt', '20 × 10 m, uzavřený stěnami', '23,77 m na délku, otevřený', '9,75 × 6,4 m, uzavřený'],
    ['Podání', 'Spodem, po odrazu od země', 'Vrchem', 'Na přední stěnu'],
    ['Stěny', 'Ve hře po dopadu na zem', 'Nejsou', 'Ve hře stále'],
    ['Raketa', 'Plná, s otvory, bez výpletu', 'S výpletem', 'S výpletem'],
    ['První pěkné výměny', 'Obvykle během první hodiny', 'Spíš po několika lekcích', 'Po několika hodinách'],
])
RAK = T(['Tvar', 'Jak se chová', 'Komu sedne'], [
    ['Kulatá', 'Největší účinná plocha uprostřed, snadná kontrola', 'Začátečníci a rekreační hráči'],
    ['Kapka', 'Kompromis mezi kontrolou a silou', 'Mírně pokročilí'],
    ['Diamant', 'Těžiště výš v hlavě, víc síly, méně odpouští', 'Pokročilí útoční hráči'],
])

GUIDES['co-je-padel'] = dict(
    name='Co je padel',
    h1='Co je padel a jak se hraje: pravidla, kurt a výběr rakety',
    seo_title='Co je padel a jak se hraje: pravidla pro začátečníky',
    seo_desc='Co je padel, jak se hraje a čím se liší od tenisu a squashe. Pravidla podání, hra o stěnu, počítání bodů, rozměry kurtu a jakou raketu na začátek vybrat.',
    intro_html=(
        '<p><strong>Co je padel?</strong> Raketový sport pro čtyři hráče, který kombinuje tenis a squash. Hraje se na menším kurtu se sítí uprostřed, který je dokola uzavřený stěnami a pletivem. Míček se smí po dopadu na zem odrazit od stěny a hra pokračuje. '
        'Boduje se jako v tenise, podává se ale spodem a raketa nemá výplet. Díky tomu se dá slušně hrát už po první hodině.</p>'
        '<p>V článku vysvětlíme pravidla krok za krokem, hlavně to, co se stěnami smíte a nesmíte. Přidali jsme srovnání s tenisem a squashem, výběr první rakety a rady, na které si vzpomenete při první rezervaci kurtu.</p>'
    ),
    sections=[
        dict(h2='Odkud se padel vzal',
             html=(
                 '<p>Za autora hry se považuje Enrique Corcuera, který si v roce 1969 v mexickém Acapulku upravil kurt u svého domu. Prostor mu ohraničily zdi a z nouze se stala nejzábavnější část hry. Odtud se padel rozšířil do Španělska a Argentiny, kde patří k nejoblíbenějším rekreačním sportům.</p>'
                 '<p>V češtině se setkáte s názvy padel, padel tenis i „paddle“. Poslední tvar je matoucí, protože se tak říká i jiným hrám a také pádlování na prkně. Při hledání kurtu nebo vybavení proto pište <strong>padel</strong>.</p>'
             )),
        dict(h2='Jak vypadá kurt',
             html=(
                 '<p>Hrací plocha má 20 × 10 metrů a napůl ji dělí síť, která je uprostřed vysoká 88 cm a na krajích nejvýš 92 cm. Za základní čárou stojí pevná stěna, dnes nejčastěji skleněná, a po stranách se střídá stěna s kovovým pletivem. Celé ohrazení je vysoké tři až čtyři metry.</p>'
                 '<p>Rozdíl mezi stěnou a pletivem je důležitý. Od skla se míček odrazí předvídatelně, od pletiva kamkoli. Pravidla s oběma zacházejí různě, jak uvidíte níže.</p>'
                 '<p>Povrch bývá umělá tráva s pískem. Venkovní kurty se používají i v chladnějších měsících, pokud neprší a sklo není mokré. Na zimu jsou praktičtější haly a nafukovací zastřešení.</p>'
             )),
        dict(h2='Pravidla podání',
             html=(
                 '<p>Podává se spodem a je to hlavní důvod, proč padel nováčky neodradí. Postup je jednoduchý:</p>'
                 '<ol><li>Postavte se za čáru podání na svoji polovinu.</li><li>Míček pusťte na zem a po odrazu ho zahrajte ve výšce pasu nebo níž. Aspoň jedna noha musí zůstat na zemi.</li>'
                 '<li>Pošlete ho křížem přes síť do protějšího čtverce pro podání.</li><li>Když se tam odrazí a pak narazí do skla, je podání dobré a hraje se dál. Když po dopadu narazí do pletiva dřív, než podruhé dopadne, je to chyba.</li></ol>'
                 '<p>Máte dva pokusy jako v tenise. Když míček zavadí o síť a přesto dopadne správně, podání se opakuje. Kdo prokazí oba pokusy, ztrácí bod.</p>'
             )),
        dict(h2='Hra o stěnu: co je dovolené',
             html=(
                 '<p>Zapamatujte si jednu větu: <strong>nejdřív zem, potom stěna</strong>. Míček od vás musí na polovině soupeřů nejprve dopadnout na zem. Teprve pak se může odrazit od skla nebo pletiva.</p>'
                 '<ul><li><strong>Letí rovnou do soupeřovy stěny nebo pletiva?</strong> Bod pro soupeře, je to stejné jako aut.</li>'
                 '<li><strong>Dopadl u vás na zem a odrazil se od skla?</strong> Klidně počkejte a zahrajte ho až po odrazu. Podruhé už ale na zem spadnout nesmí.</li>'
                 '<li><strong>Nestíháte se otočit?</strong> Můžete míček zahrát o vlastní zadní sklo tak, aby se od něj odrazil přes síť. O pletivo na své straně hrát nesmíte.</li>'
                 '<li><strong>Volej</strong> je dovolený, jen ne při příjmu podání.</li></ul>'
                 '<p>Zpočátku budete chtít všechno trefit před sklem. Zkuste pravý opak. Ustupte o krok, nechte míček projít a zahrajte ho, až se vrací. Získáte vteřinu navíc a výměna se uklidní.</p>'
             )),
        dict(h2='Modelová výměna krok za krokem',
             html=(
                 '<p>Pravidla o stěnách se nejlíp pochopí na příkladu. Takhle může vypadat jeden bod mezi páry A a B:</p>'
                 '<ol><li>Hráč A podá spodem křížem do čtverce soupeřů. Míček dopadne na zem a odrazí se do bočního skla. Podání platí.</li>'
                 '<li>Hráč B počká, až se míček od skla vrátí, a zahraje vysoký lob nad hlavy soupeřů u sítě.</li>'
                 '<li>Lob dopadne vzadu na zem a odrazí se od zadního skla. Pár A ustoupí a míček po odrazu vrátí doprostřed.</li>'
                 '<li>Druhý hráč z páru B smečuje. Míček letí ze vzduchu přímo do zadního skla soupeřů, aniž by předtím dopadl na zem.</li></ol>'
                 '<p>Komu patří bod? Páru A. Smeč vypadala efektně, ale míček musel na jeho polovině nejdřív dopadnout na zem. Přesně tahle chyba stojí nováčky nejvíc bodů, protože v tenise by se podobně tvrdý úder k plotu vůbec nedostal.</p>'
                 '<p>Kdyby stejná smeč dopadla před sklo a vyskočila zpátky přes síť na polovinu páru B, byl by to naopak vítězný úder, pokud by se jí soupeři nestihli dotknout.</p>'
             )),
        dict(h2='Počítání bodů',
             html=(
                 '<p>Počítá se jako v tenise: 15, 30, 40, hra. Set vyhrává pár, který získá šest her s náskokem dvou, a zápas se obvykle hraje na dva vítězné sety.</p>'
                 '<p>Při shodě 40:40 existují dvě možnosti. Klasicky se hraje na výhodu, dokud jeden pár nezíská dva body po sobě. Na některých turnajích se hraje takzvaný <strong>zlatý bod</strong>, kdy o hře rozhodne jediná výměna. Domluvte se předem, ve volné hře se zlatý bod hodí, protože šetří čas na kurtu.</p>'
             )),
        dict(h2='Padel, tenis a squash vedle sebe',
             html=(
                 '<p>Pokud už jste drželi jinou raketu, tabulka vám ukáže, co bude jiné:</p>' + CMP +
                 '<p>Tenisté mívají zpočátku potíž s tím, že švihnou příliš velkým obloukem a míček skončí v zadním skle soupeře. Squashisté naopak dobře čtou odrazy, ale chvíli si zvykají na síť. Čím se řídí hra mezi čtyřmi stěnami, vysvětlují <a href="/pravidla-squashe/">pravidla squashe</a>.</p>'
             ), cat='tenis', n=4),
        dict(h2='Jak vybrat první raketu',
             html=(
                 '<p>Padelová raketa je plná, má v sobě otvory a poutko na zápěstí. Poutko si vždycky nasaďte, protože na malém kurtu by vyklouznutá raketa mohla někoho zranit. Nejvíc o jejím chování rozhoduje tvar hlavy:</p>' + RAK +
                 '<p>Pro začátek volte kulatý tvar, měkčí jádro a spíš lehčí raketu. Těžká a tvrdá raketa dává víc síly, ale unaví předloktí a snadno z ní bolí loket. Než utratíte víc peněz, půjčte si na kurtu dva různé modely a porovnejte je.</p>'
                 '<p>Míčky vypadají jako tenisové, mají ale o něco nižší tlak. Na první hraní běžný tenisový míč nevadí, jen bude o něco víc skákat. Rakety, míčky i tašky porovnáte v kategorii <a href="/padel/">padel</a>.</p>'
             ), cat='padel', n=4),
        dict(h2='Boty a oblečení',
             html=(
                 '<p>Speciální oblečení nepotřebujete, stačí sportovní tričko a kraťasy. Na botách ale nešetřete. Na umělé trávě s pískem se hodně zastavuje a mění směr, takže hledejte pevnou patu, boční oporu a podrážku se vzorkem do rybí kosti. '
                 'Poslouží i <a href="/tenisova-obuv/">tenisová obuv</a> na antuku. Běžecké boty nechte doma, mají vysokou měkkou podešev a noha se v nich při úkroku překlápí.</p>'
             ), cat='tenisova-obuv', n=4),
        dict(h2='Taktika pro první zápasy',
             html=(
                 '<ol><li><strong>Hrajte jako dvojice.</strong> Pohybujte se s parťákem společně dopředu, dozadu i do stran, jako by vás spojovalo dvoumetrové lano.</li>'
                 '<li><strong>Choďte na síť.</strong> Většina bodů se vyhrává tam. Po podání běžte dopředu.</li>'
                 '<li><strong>Používejte lob.</strong> Když vás soupeř u sítě tlačí, vysoký míček do rohu ho pošle dozadu a vy získáte prostor.</li>'
                 '<li><strong>Hrajte doprostřed.</strong> Míček mezi oba soupeře vyvolá otázku „tvůj, nebo můj?“ a síť je tam navíc nejnižší.</li>'
                 '<li><strong>Méně síly, víc trpělivosti.</strong> Prudká rána se od skla vrátí a soupeři z ní udělají snadný úder.</li></ol>'
                 '<p>Na kurtu mluvte. Krátké „já“ nebo „nech“ ušetří víc bodů než lepší raketa.</p>'
             )),
        dict(h2='Kolik to stojí a jak začít',
             html=(
                 '<p>Kurt se rezervuje na hodinu nebo devadesát minut a cena se dělí mezi čtyři hráče. Liší se podle města, denní doby a toho, jestli je kurt krytý, proto se podívejte do rezervačního systému konkrétního klubu. Dopoledne a brzy odpoledne bývá levněji. Rakety se na většině míst půjčují.</p>'
                 '<p>Chybí vám spoluhráči? Kluby pořádají otevřená hraní pro nováčky, kde vás rozdělí podle úrovně. Jedna hodina s trenérem na začátku ušetří spoustu zlozvyků, hlavně u hry po odrazu od skla.</p>'
             )),
    ],
    faq=[
        ('Kolik lidí je potřeba na padel?', '<p>Čtyři, hraje se dva na dva. Existují i menší kurty pro dvouhru, je jich ale málo.</p>'),
        ('Je padel lehčí než tenis?', '<p>Na začátku ano. Podává se spodem, kurt je menší a sklo vrací do hry míčky, které by v tenise byly ztracené. Na vyšší úrovni je ale takticky náročný.</p>'),
        ('Může se míček v padelu odrazit od stěny?', '<p>Ano, ale vždy až po dopadu na zem. Když na polovině soupeřů zasáhne stěnu přímo ze vzduchu, bod získávají oni.</p>'),
        ('Dá se padel hrát s tenisovou raketou?', '<p>Ne. Používá se kratší plná raketa bez výpletu, s otvory a poutkem na zápěstí. Tenisová raketa je na malém kurtu dlouhá a může poškodit sklo.</p>'),
        ('Jak dlouho se padel hraje?', '<p>Běžná rezervace trvá 60 nebo 90 minut. Pro čtyři začátečníky je hodina akorát na vysvětlení pravidel a jeden až dva sety.</p>'),
        ('Je padel vhodný pro děti a seniory?', '<p>Ano. Malý kurt znamená méně běhání a ve čtyřhře se dá tempo přizpůsobit. Při potížích s klouby nebo srdcem se nejdřív poraďte s lékařem.</p>'),
        ('Jaký je rozdíl mezi padelem a pickleballem?', '<p>Pickleball se hraje s děrovaným plastovým míčkem na otevřeném hřišti bez stěn. Padel má kurt uzavřený stěnami, které patří do hry, a míček podobný tenisovému.</p>'),
    ],
    cats=['padel', 'tenis', 'squash'],
    updated='2026-12-24',
)
