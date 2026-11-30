"""sporteka.cz — wave 35a (30. 11. 2026): long texts for the new categories detske-inline-brusle, detske-brusle-na-led,
tenisove-micky and palky-na-stolni-tenis. General information only, no prices, no product counts, no health promises.
Brand links only for slugs in scripts/znacky_slugy.txt. Left out (not verifiable): specific models, exact size charts.
"""
from texty_vlna1a import T

NEW = {}

# ------------------------------------------------------------------ detske-inline-brusle
NEW['detske-inline-brusle'] = dict(long=True,
    title='Dětské kolečkové brusle a dětské inline brusle',
    desc='Dětské kolečkové brusle a inline brusle: posuvné velikosti, 3 a 4 kolečka, kolečka a ložiska. Jak vybrat bezpečně a na co rodiče často zapomínají.',
    intro='<p><strong>Kolečkové brusle dětské</strong> jsou obuv s kolečky v řadě, kterou dítě využije na hřišti, cyklostezce nebo na rovném asfaltu před domem. Dětská noha roste rychle, a proto většina modelů používá posuvnou skořepinu, která se prodlužuje o několik velikostí. Díky tomu brusle vydrží víc než jednu sezonu a nemusíte je měnit po pár měsících.</p>'
          '<p>V nabídce najdete začátečnické brusle se třemi kolečky pro nejmenší, čtyřkolečkové rekreační modely, brusle s pevnější botou pro školáky a také slalomové či fitness konstrukce pro starší děti. Vyrábí je <a href="/znacka/tempish/">Tempish</a>, <a href="/znacka/spokey/">Spokey</a>, <a href="/znacka/powerslide/">Powerslide</a>, <a href="/znacka/rollerblade/">Rollerblade</a>, <a href="/znacka/oxelo/">Oxelo</a>, <a href="/znacka/roces/">Roces</a>, <a href="/znacka/k2/">K2</a> nebo <a href="/znacka/nils/">Nils</a>. Dospělé modely najdete v nadřazené kategorii <a href="/inline-brusle/">inline brusle</a>, u každého produktu pak porovnáte nabídky českých obchodů.</p>',
    guide='<h2>Čím se dětské inline brusle liší od dospělých</h2>'
          '<p>Dětské brusle jsou lehčí a mají nižší těžiště, aby se na nich dalo udržet rovnováhu. Boty bývají z měkčího plastu s polstrovaným vnitřkem, přezky a suché zipy se dají ovládat menšími prsty. Hlavní rozdíl ale spočívá v nastavitelné velikosti. Rozsah obvykle pokrývá čtyři velikosti, třeba od 29 do 32, a mění se posunutím patky na bocích boty nebo stlačením tlačítka. Po zvětšení se prodlouží i rám s kolečky, takže se brusle nemusí kupovat po půl roce znovu.</p>'
          '<h2>Typy dětských brusliček</h2>'
          + T(['Typ', 'Co nabízí', 'Pro koho'], [
              ['Třikolečkové brusle', 'nízký stabilní rám, jednoduché zapínání', 'nejmenší děti a první pokusy'],
              ['Čtyřkolečkové rekreační', 'delší rám, lepší rychlost a stabilita v zatáčkách', 'děti, které už jezdí samostatně'],
              ['Posuvné brusle', 'rostoucí skořepina s rozsahem několika velikostí', 'rodiče, kteří chtějí vybavení na více sezon'],
              ['Fitness a slalomové', 'pevnější bota, větší kolečka, často lepší ložiska', 'starší děti, které se chtějí zlepšovat'],
              ['Agresivní a freestyle', 'malá kolečka, zesílený rám a podrážka', 'zkušení dětští jezdci v skateparku']]) +
          '<p>Třikolečkové brusle mají rám s kolečky těsně u sebe, takže se dětem lépe drží rovnováha a rozjíždí se na nich snáz. Čtyři kolečka znamenají delší opěrnou plochu, vyšší rychlost a jistější jízdu v rovině. Hodí se ve chvíli, kdy dítě zvládne brzdit a nebojí se zatáček. Pokud dítě začíná, nemusíte hned kupovat nejlepší model, ale pohodlný a dobře drží.</p>'
          '<h2>Jak vybrat velikost</h2>'
          '<p>Změřte nohu dítěte od paty po špičku, nejlépe odpoledne a na rovné podložce. K naměřené délce přičtěte rezervu, kterou doporučuje výrobce, protože brusle se vybírá podle délky chodidla, ne podle běžné obuvi. U posuvných modelů zvolte rozsah tak, aby noha ležela uprostřed, ne na jeho spodní hranici. Pokud dítě stojí na horním konci rozsahu, brusle mu za pár měsíců přestanou vyhovovat. Pomůže také obecná <a href="/tabulka-velikosti/">tabulka velikostí</a>, ale konkrétní označení vždy porovnejte s tabulkou výrobce.</p>'
          '<p>Při zkoušce nechte dítě stát se zapnutou bruslí a mírně pokrčenými koleny. Špička se má lehce dotýkat přední části skořepiny a pata sedět pevně vzadu. Jestli se při předklonu pata zvedá, je bota příliš velká nebo nedotažená. Tlak na kotníku, bolest nártu nebo škrábání naopak znamenají, že je potřeba jiný střih. Ponožky mají být tenké a vyšší, aby se na jazyku netvořily záhyby.</p>'
          '<h2>Kolečka, ložiska a rám</h2>'
          '<p>Průměr koleček se u dětských modelů pohybuje zhruba od 60 do 80 milimetrů. Menší kolečka jsou obratná a lehká, větší se odvalují rychleji a hladce přejedou drobné nerovnosti. Tvrdost se udává v jednotkách A a čím je číslo vyšší, tím je kolečko tvrdší, vydrží déle a hůř drží na hrubém povrchu. Měkčí kolečko lépe tlumí vibrace a drží na asfaltu. Ložiska nesou označení ABEC 3, 5 nebo 7. Vyšší číslo ale říká jen to, jak přesně jsou ložiska vyrobená, ne jak dlouho vydrží nebo jak rychle se kolečko točí. Pro dítě je důležitější pravidelné čištění než číslo na krabici.</p>'
          '<p>Rám bývá plastový nebo hliníkový. Plastový je levnější a lehčí, hliníkový tuhý a lépe přenáší sílu. Pro začátečníka obvykle stačí plast. Důležitější je, aby rám šel sundat a kolečka se dala vyměnit, protože nejvíc se opotřebují vnitřní okraje koleček.</p>'
          '<h2>Brzda, zapínání a tvar skořepiny</h2>'
          '<p>Začátečnické brusle mívají brzdu na pravé noze, která se přidržuje špičkou nebo patou. Dítě se brzdění musí naučit, než vyrazí z rovného hřiště na cestu s provozem. Zapínání bývá řešené kombinací přezky, ráčny a suchého zipu. Přezka s ráčnou drží pevněji, suchý zip se dětem zapíná snáz. Čím vyšší je skořepina, tím víc podepírá kotník, ale zároveň omezuje pohyblivost, takže u menších dětí je lepší středně vysoká bota s pevným podpatkem.</p>'
          '<h2>První kroky a základní bezpečnost</h2>'
          '<p>Před jízdou dítěti obecně doporučujeme nasadit helmu, chrániče kolen, loktů a zápěstí. Výbavu pro inline sporty najdete v kategorii <a href="/chranice-a-helmy/">chrániče a helmy</a>. Dítě by se mělo nejdřív učit stát, chodit po trávě nebo na koberci a pak se rozjíždět na hladkém rovném povrchu bez provozu. Naučte ho také padat dopředu na chrániče a brzdit dřív, než pojede z kopce. Úplné začátečníky vezměte na hřiště nebo do haly, ne na silnici ani do prudkého svahu. Samozřejmostí je dohled dospělého a pravidla pro bruslení v provozu, která se v zemích liší.</p>'
          '<h2>Kdy kupovat posuvné a kdy pevné brusle</h2>'
          '<p>Posuvné modely jsou praktické pro děti, které rychle rostou, a pro rodinu s více dětmi, kde brusle dědí mladší sourozenec. Mají ale konstrukční kompromis: skořepina bývá měkčí a méně drží kotník. Pevné brusle sedí přesněji, hodí se pro starší dítě, které bruslí pravidelně a plánuje závody nebo slalom. U dětí od školního věku proto zvažte, jak často budou brusle používat. Příležitostné bruslení na prázdninách stačí pokrýt posuvným modelem.</p>'
          '<h2>Údržba a skladování</h2>'
          '<p>Po jízdě v mokru brusle otřete, vyndejte vložky a nechte je vyschnout při pokojové teplotě, ne u radiátoru. Kolečka občas přehoďte mezi pozicemi, protože se opotřebovávají nerovnoměrně. Pokud se kolečko netočí nebo vrže, bývá to prach v ložisku, který se dá vyčistit. Uložte brusle na suché místo mimo mráz a vyhněte se dlouhému pobytu na slunci. Šrouby rámu kontrolujte po několika jízdách a podle návodu je dotáhněte.</p>'
          '<h2>Časté chyby při výběru</h2>'
          '<ul><li>Koupě o dvě velikosti větší „na růst“, kdy dítě nemá kontrolu nad botou.</li>'
          '<li>Rozsah velikosti vybraný tak, že dítěti sedí jen na horním konci.</li>'
          '<li>Výběr podle barvy nebo postavy z filmu bez ohledu na zapínání a kvalitu rámu.</li>'
          '<li>Podcenění chráničů a helmy, které by měly být součástí první koupě.</li>'
          '<li>Zaměření na číslo ABEC místo pohodlí a pevného sedu.</li>'
          '<li>Nácvik jízdy hned na silnici místo na hřišti.</li></ul>'
          '<h2>Co dál</h2>'
          '<p>Pro starší děti a dospělé s větší velikostí nohy si prohlédněte <a href="/inline-brusle/">inline brusle</a>. Jestli vás zajímá další pohyb na kolečkách, podívejte se do kategorie <a href="/kolobezky-a-brusle/">koloběžky, brusle a skateboardy</a> a také do <a href="/kolobezky/">koloběžek</a>. Na zimu pak pomůže přehled <a href="/detske-brusle-na-led/">dětských bruslí na led</a>. Ceny, dostupnost a doprava se mezi obchody liší, proto se na detailu produktu vyplatí porovnat více nabídek.</p>',
    faq=[
        ('Od kolika let dítě zvládne kolečkové brusle?', 'Záleží na koordinaci, ne na věku. Některé děti začínají kolem čtyř až pěti let, jiné později. Důležité je, aby dítě stálo stabilně a mělo pod dohledem dospělého vhodný povrch.'),
        ('Mají mít začátečnické brusle tři, nebo čtyři kolečka?', 'Tři kolečka mají kratší rám a hodí se pro nejmenší. Čtyři jsou stabilnější při rychlosti a vhodné, když už dítě zvládá základy.'),
        ('Jak poznat správnou velikost dětských inline bruslí?', 'Změřte délku chodidla a porovnejte ji s tabulkou výrobce. Špička se má lehce dotýkat skořepiny, pata sedět pevně a dítě se v botě nesmí kývat.'),
        ('Vyplatí se posuvné brusle?', 'Pro rychle rostoucí děti ano, protože vydrží několik velikostí. Mají ale měkčí skořepinu, takže pro pravidelný trénink bývají vhodnější pevné modely.'),
        ('Na co si dát pozor u ložisek a koleček?', 'Číslo ABEC říká hlavně přesnost výroby. Pro dítě je důležitější tvrdost koleček, pevný rám a čistá ložiska, která se točí volně.'),
        ('Jakou ochranu dítě potřebuje?', 'Obecně se doporučují helma, chrániče kolen, loktů a zápěstí. Správnou velikost zkontrolujte podle návodu výrobce.'),
        ('Kde se má dítě učit bruslit?', 'Na hladkém rovném povrchu bez provozu, například na hřišti nebo v hale. Z kopců a silnice je lepší se držet dál, dokud nezvládne brzdit.'),
        ('Jak často vyměňovat kolečka?', 'Když jsou opotřebená do nerovného tvaru nebo ztratila přilnavost. Přehazování mezi pozicemi prodlouží jejich životnost.'),
        ('Jak čistit a skladovat dětské brusle?', 'Po jízdě otřete prach a vlhkost, vyndejte vložky a sušte při pokojové teplotě. Skladujte na suchu mimo mráz a přímé slunce.'),
        ('Jsou kolečkové brusle vhodné i do skateparku?', 'Do parku patří spíš agresivní nebo freestyle modely s pevným rámem. Rekreační posuvné brusle na skoky ani triky stavěné nejsou.'),
    ])

# ------------------------------------------------------------------ detske-brusle-na-led
NEW['detske-brusle-na-led'] = dict(long=True,
    title='Dětské brusle na led – kačenky i roztahovací',
    desc='Dětské brusle na led: kačenky, roztahovací, rekreační i juniorské modely. Jak vybrat velikost, ostří a první pár na zimní stadion. Porovnejte nabídky.',
    intro='<p><strong>Dětské brusle na led</strong> jsou obuv s ocelovým ostřím, na které dítě poprvé vyjede na zamrzlý rybník nebo zimní stadion. Pro začátek jsou nejvhodnější měkké rekreační brusle s teplým vnitřkem a pevným kotníkem, případně roztahovací modely, které s dítětem rostou. Úplně nejmenším pomáhají kačenky, tedy dvojitá ostří připevněná na zimní botu.</p>'
          '<p>V kategorii najdete kačenky, roztahovací brusle na několik velikostí, rekreační modely pro bruslení na veřejném bruslení a juniorské konstrukce pro děti, které chodí na trénink. Kolekce nabízejí značky jako <a href="/znacka/botas/">Botas</a>, <a href="/znacka/tempish/">Tempish</a>, <a href="/znacka/spokey/">Spokey</a>, <a href="/znacka/bauer/">Bauer</a>, <a href="/znacka/ccm/">CCM</a>, <a href="/znacka/nils/">Nils</a> nebo <a href="/znacka/roces/">Roces</a>. Hokejové dětské brusle najdete v kategorii <a href="/hokejove-brusle/">hokejové brusle</a>. U každého produktu srovnáte nabídky českých obchodů.</p>',
    guide='<h2>Jak se liší typy dětských bruslí</h2>'
          '<p>Brusle na led se dělí podle toho, kam s nimi dítě chodí. Některé jsou stavěné na veřejné bruslení, jiné na hokej nebo krasobruslení a další na obojí. Rozdíl je v tvaru boty, tuhosti a v ostří. Špatně zvolený typ se pozná podle toho, že dítě bruslí nejistě nebo mu bota tiskne.</p>'
          + T(['Typ', 'Charakteristika', 'Pro koho'], [
              ['Kačenky', 'dvojité ostří, které se upíná na zimní botu', 'nejmenší děti při prvních krocích na ledu'],
              ['Roztahovací brusle', 'skořepina s rozsahem několika velikostí', 'děti, které rychle rostou'],
              ['Rekreační brusle', 'měkká bota, polstrování, jednoduché zapínání', 'veřejné bruslení a rodinné výlety'],
              ['Krasobruslařské', 'vyšší kotník, zoubky na špičce ostří', 'děti v kroužku krasobruslení'],
              ['Juniorské brusle', 'pevnější konstrukce, přesnější sed', 'děti, které chodí na pravidelný trénink']]) +
          '<p>Kačenky mají dva paralelní nože, které dítěti pomáhají udržet rovnováhu. Připevňují se na běžnou zimní obuv popruhy nebo klipy, takže dítě nepotřebuje tvrdou botu. Za pár výjezdů ale obvykle poznáte, kdy jsou malé: dítě přestane potřebovat podporu a přejde na jednoostřové brusle. Roztahovací brusle jsou nejpraktičtější kompromis pro rodiny. Pata se posunuje o několik velikostí, bota je měkčí, ale pro začátečníka dostatečně opěrná.</p>'
          '<p>Rekreační modely vypadají jako městské boty s ostřím. Mají měkčí skořepinu, zateplení a často i kombinaci šněrování a přezky. Pro pravidelné bruslení jednou za týden jsou dostačující. Krasobruslařské brusle mají vyšší a pevnější kotník a ostří se zoubky na špičce, která slouží ke skokům. Hokejové brusle naopak mají nižší bota a rovné ostří, jak se píše v kategorii <a href="/hokejove-brusle/">hokejové brusle</a>. Detaily si prohlédněte v kategoriích <a href="/krasobruslarske-brusle/">krasobruslařské brusle</a> a <a href="/rekreacni-brusle/">rekreační brusle na led</a>.</p>'
          '<h2>Jak vybrat velikost</h2>'
          '<p>Brusle na led bývají označeny evropskou velikostí, ale střih se mezi značkami liší. U rekreačních modelů se vybírá velikost podobná jako u běžné obuvi, u hokejových a sportovních je potřeba často zvolit menší. Výrobce uvádí v popisu tabulku, kterou má dítě porovnat s délkou chodidla. Změřte nohu od paty po nejdelší prst a k naměřené hodnotě použijte rezervu podle tabulky. Obecná <a href="/tabulka-velikosti/">tabulka velikostí</a> poslouží jako orientace, ale vždy rozhoduje značka.</p>'
          '<p>Při zkoušce dítě zapněte, nechte ho chvíli stát a lehce pokrčit kolena. Špička se má dotýkat, ale netlačit. Pata se nesmí zvedat při předklonu a kotník nesmí klesat dovnitř nebo ven. Silné ponožky nejsou dobrý nápad, protože stlačují nohu a zmenšují prokrvení. Stačí tenká sportovní ponožka, která nemá švy ani záhyby.</p>'
          '<h2>Ostří a jeho ošetření</h2>'
          '<p>Ostří je ocelový nůž s dutým výbrusem, který dítěti dovoluje kontrolovat směr a brzdit. Nová ostří nemusí být ostrá hned po koupi a u dětí je vhodné nechat je u odborníka zkontrolovat a případně nabrousit. Po bruslení ostří otřete suchým hadrem a vložte do textilního chrániče, aby nezrezivělo. Při chůzi po betonu nebo dlažbě používejte gumové návleky, jinak se ostří rychle otupí. Ostří uložte na suchém místě, ne ve vlhké tašce.</p>'
          '<h2>Zapínání: šněrování, přezky a kombinace</h2>'
          '<p>Šněrování nabízí nejpřesnější nastavení, ale děti si ho zatím neumějí samy utáhnout. Přezky a suché zipy jsou rychlé a snadno se ovládají, ale tlačí na jednom místě. Kombinace obou, kdy špička a nárt se šněrují a kotník drží přezka, bývá u rekreačních bruslí oblíbená. U menších dětí vybírejte takové zapínání, které zvládne dospělý za minutu. Zkontrolujte také, zda přezky drží po celé zimní sezoně a jazyk nepadá do strany.</p>'
          '<h2>Jak má sedět první pár</h2>'
          '<p>Zeptejte se dítěte, jestli necítí tlak, a zkontrolujte kotníky. Bota musí držet kotník vzpřímeně, a ne se prohýbat dovnitř. Teplé vnitřní vyložení je důležité pro dětské nohy, které rychle prochladnou. Příliš měkká bota ale nepodepře kotník, takže dítě pak jezdí na vnitřních hranách. Pokud dítě po několika minutách nechce jít, bota většinou něco tlačí. Při pochybnostech vyberte raději modely s nastavitelnou velikostí a pevnější patou.</p>'
          '<h2>Ochrana při bruslení</h2>'
          '<p>Při pádech je led tvrdý, proto se u dětí obecně doporučuje helma, rukavice a v případě potřeby chrániče kolen nebo loktů. Výbavu najdete v kategoriích <a href="/chranice-a-helmy/">chrániče a helmy</a>, <a href="/hokejove-helmy-a-mrizky/">hokejové helmy a mřížky</a> a <a href="/hokejove-chranice/">hokejová výstroj a chrániče</a>. Správnou velikost kontrolujte podle návodu výrobce. Dítě by mělo bruslit pod dohledem dospělého, na ledě bez davu a se zapnutými bruslemi.</p>'
          '<h2>První lekce na ledě</h2>'
          '<p>Nejmenší děti učte nejdřív stát, chodit po ledě v malých krůčcích a bezpečně padat na bok. Pomoci může opěrná pomůcka, kterou dítě drží, ale nenechávejte ho s ní bez dozoru. Po první hodině je dobré dát pauzu a zahřát nohy, protože se brusle lépe ovládají v teple. Další rady a přehled najdete v průvodci <a href="/brusle-na-led/">brusle na led</a> a v textu <a href="/zimni-radovanky-s-detmi/">zimní radovánky s dětmi</a>.</p>'
          '<h2>Časté chyby</h2>'
          '<ul><li>Koupě o dvě velikosti větší, kdy se noha v botě kývá a dítě padá.</li>'
          '<li>Silné ponožky, které stlačují nohu a vedou k chladu.</li>'
          '<li>Neošetřené ostří uložené ve vlhku, které rychle rezaví.</li>'
          '<li>Příliš měkká bota, která nedrží kotník dovnitř.</li>'
          '<li>Pokračování v bruslení s tlačícími botami místo výměny.</li>'
          '<li>Bruslení na rybníku bez kontroly tloušťky ledu.</li></ul>'
          '<h2>Co dál</h2>'
          '<p>Přehled zimních aktivit najdete v kategorii <a href="/zimni-sporty/">zimní sporty</a> a o zimní obuvi pro bruslení pojednává také nadřazená <a href="/brusle/">kategorie zimní brusle</a>. Pro starší děti zvažte <a href="/detske-lyze/">dětské lyže</a>. Ceny a dostupnost se v e-shopech liší, nákup dokončíte přímo u vybraného prodejce.</p>',
    faq=[
        ('Kdy dítěti koupit první brusle na led?', 'Záleží na jeho stabilitě při chůzi a zájmu. Mnoho dětí začíná kolem čtyř let na kačenkách nebo roztahovacích bruslích.'),
        ('K čemu jsou kačenky?', 'Kačenky mají dvě ostří a upínají se na zimní botu. Pomáhají nejmenším dětem při prvních krocích na ledu.'),
        ('Vyplatí se roztahovací brusle?', 'Pro rychle rostoucí děti ano, protože se prodlužují o několik velikostí. Skořepina bývá měkčí, takže pro trénink jsou vhodnější pevné modely.'),
        ('Jakou velikost dětských bruslí zvolit?', 'Změřte chodidlo a porovnejte hodnotu s tabulkou výrobce. Špička se má lehce dotýkat, pata nesmí při předklonu zvedat.'),
        ('Jaké ponožky se hodí do bruslí?', 'Tenké sportovní ponožky bez švů a záhybů. Silné ponožky stlačují nohu a nezlepšují teplo.'),
        ('Čím se liší rekreační a hokejové dětské brusle?', 'Rekreační mají měkčí botu a rovnější sed, hokejové mají nižší střih, pevnější skořepinu a jiný tvar ostří. Hokejové najdete v samostatné kategorii.'),
        ('Jak se starat o ostří?', 'Po bruslení ho osušte, uložte do textilního chrániče a na chůzi mimo led používejte gumové návleky.'),
        ('Je potřeba dětem brousit nová ostří?', 'Může se hodit kontrola odborníkem před první jízdou, protože výbrus u nových bruslí nemusí být ideální.'),
        ('Jaké chrániče dítě potřebuje?', 'Obecně se doporučuje helma, rukavice a případně chrániče kolen a loktů. Správnou velikost uvádí výrobce.'),
        ('Jak poznám, že brusle tlačí?', 'Dítě si stěžuje na bolest nártu nebo kotníku, nechce jít na led nebo se mu při předklonu zvedá pata. V tom případě zkuste jinou velikost nebo střih.'),
    ])

# ------------------------------------------------------------------ tenisove-micky
NEW['tenisove-micky'] = dict(long=True,
    title='Tenisové míčky – turnajové, tréninkové i dětské',
    desc='Tenisové míčky: tlakové a bezetlakové, typ 1 až 3, dětské stage míčky pro červený, oranžový a zelený kurt. Jak vybrat na povrch a trénink.',
    intro='<p><strong>Tenisové míčky</strong> se liší tlakem, filcem, určením pro povrch i tím, pro koho jsou vyrobené. Tlakové míčky mají živější odskok, ale ztrácejí tlak i v zavřené dóze. Bezetlakové vydrží déle a hodí se k trénování nebo na podavač míčků. Děti hrají na zvláštních pomalejších míčcích, které jim pomáhají zvládnout techniku a hrát na menším kurtu.</p>'
          '<p>V kategorii najdete turnajové tuby po třech nebo čtyřech kusech, kyblíky na trénink, bezetlakové míčky a také dětské stage míčky v červené, oranžové a zelené barvě. Prodávají je například <a href="/znacka/wilson/">Wilson</a>, <a href="/znacka/head/">Head</a>, <a href="/znacka/babolat/">Babolat</a>, <a href="/znacka/dunlop/">Dunlop</a>, <a href="/znacka/penn/">Penn</a>, <a href="/znacka/slazenger/">Slazenger</a> a <a href="/znacka/artengo/">Artengo</a>. Rakety pro stejnou hru najdete v kategorii <a href="/tenisove-rakety/">tenisové rakety</a>, u každého produktu pak porovnáte nabídky obchodů.</p>',
    guide='<h2>Tlakové a bezetlakové míčky</h2>'
          '<p>Tlakový míček je dutý a uvnitř nese stlačený vzduch nebo plyn. Díky tomu se po dopadu rychle vrací do tvaru, odskakuje živě a hráč cítí odezvu. Plyn ale s časem uniká, a to i z hrací plochy, protože guma není úplně těsná. Proto se tlakové míčky prodávají v uzavřené tubě pod přetlakem a po otevření ztrácejí život. Za pár hodin hry se míč změní v těžší a pomalejší kus.</p>'
          '<p>Bezetlakový míček má silnější gumový plášť a tlak uvnitř je nízký. Odskok drží stabilně mnohem déle, ale míč je tvrdší, hůř se na něm cítí kontakt a zpočátku může zatěžovat ruku. Používá se hlavně na trénink, v podavačích míčků, při hře ve vyšších polohách nebo v kyblíku na kurtu. Hobby hráčům, kteří hrají občas, se vyplatí, protože se po otevření nemusí starat o to, kdy míč zvadne.</p>'
          '<h2>Typy míčků 1, 2 a 3 podle povrchu</h2>'
          '<p>Mezinárodní tenisová federace rozlišuje tři typy hracího míčku. Typ 1 je rychlejší a míň se stlačuje, takže je určen pro pomalejší povrchy, jako je antuka. Typ 2 je standardní míček, který se hraje na většině kurtů. Typ 3 je pomalejší a větší, proto se používá na rychlých površích nebo ve vysoké nadmořské výšce. Označení se uvádí na tubě, obvykle jen drobným písmem, takže se vyplatí jej při výběru dohledat v popisu.</p>'
          + T(['Povrch', 'Charakter', 'Doporučené míčky'], [
              ['Antuka', 'pomalý, míč se zachytává do zrnitého povrchu', 'trvanlivější filc, typ 2, případně pevnější guma'],
              ['Tvrdý povrch', 'rychlý, míč bere rychlost, filc se rychle obrušuje', 'odolný filc, často označené jako extra duty'],
              ['Umělá tráva a koberec', 'rychlejší odskok, nízký kontakt', 'standardní míček pro daný povrch'],
              ['Tráva', 'rychlý, nízký odskok', 'míčky s tenčím filcem, často označené jako grass'],
              ['Hala', 'stabilní podmínky bez větru', 'standardní tlakový nebo bezetlakový míč']]) +
          '<p>Filc na míčku je tkaný z vlny a nylonu. Na tvrdém povrchu se obrušuje rychleji, proto se prodávají míčky označené jako extra duty nebo s pevnějším filcem. Na antuce filc nasává jemný prach, míč těžkne a jeho odskok se mírně mění. Pro turnaj se používá nový míč, který odpovídá schválení federace. Seznam schválených míčků najdete na webu ITF a tubu poznáte podle označení.</p>'
          '<h2>Dětské míčky stage 3, 2 a 1</h2>'
          '<p>Mezinárodní tenisová federace doporučuje pro děti systém Tenis 10s, ve kterém se hraje na menších kurtech a pomalejších míčcích. Červený míč, nazývaný stage 3, je největší a nejpomalejší a používá se na kurtu o délce 11 metrů pro nejmladší děti. Oranžový míč, stage 2, je rychlejší a hraje se na kurtu o délce 18 metrů. Zelený míč, stage 1, je téměř tak rychlý jako standardní míč a hraje se na plné délce kurtu. Pro každou fázi existují míčky s označením od jednotlivých značek, takže stačí zvolit barvu podle věku a úrovně dítěte.</p>'
          '<p>Rodiče často kupují standardní míček, protože je k dispozici všude. Pro dítě je ale výrazně těžší, odskakuje vysoko a nutí ho k nesprávné technice. Červené míčky jsou z pěny nebo z měkké gumy a hrají se na malé rakety. Dítě s nimi snadno trefí a zažije úspěch dřív, než začne stoupat nárok na sílu. Rozsah kategorií je v tomto textu orientační, proto se řiďte pokyny trenéra.</p>'
          '<h2>Turnaj, trénink a rekreace</h2>'
          '<p>Pro turnajovou hru se kupují tlakové míčky schválené ITF. U soutěží je pravidlem otevřít nové tuby těsně před zápasem a po několika hrách míč vyměnit. Pro trénink s podavačem stačí bezetlakový míč nebo levnější typ, který se při opakovaném použití neztratí. Pro děti ve školních kroužcích vyberte stage míčky podle věku. Hráči s citlivým loktem by měli zvážit pomalejší míč a pomůcky popsané v kategorii <a href="/ortezy-na-loket/">ortézy na loket</a>.</p>'
          '<h2>Co sledovat v nabídce</h2>'
          '<ul><li><strong>Počet kusů v tubě.</strong> Standardní je tuba po třech nebo čtyřech míčcích, kyblíky obsahují desítky kusů.</li>'
          '<li><strong>Typ míčku.</strong> Tlakový, bezetlakový, případně pěnový pro děti.</li>'
          '<li><strong>Určení pro povrch.</strong> Extra duty, antuka, tráva nebo univerzální.</li>'
          '<li><strong>Schválení ITF.</strong> Důležité pro soutěže a klubovou hru.</li>'
          '<li><strong>Barva a stage.</strong> Červená, oranžová a zelená pro děti.</li></ul>'
          '<h2>Jak míčky uchovat</h2>'
          '<p>Tlakové míčky uložte v uzavřené tubě, ideálně s tlakovou zátkou, která nahradí část uniklého tlaku. Skladujte je v suchu a při pokojové teplotě, protože horko i mráz mění vlastnosti gumy. Použité míčky se dají ještě využít na trénink servisu nebo pro psa. Míče s mokrým filcem nechte vyschnout, jinak plesnivějí a rychle ztrácejí tvar. Pokud mají míčky viditelně opotřebovaný filc nebo se při zmáčknutí snadno stlačí, jsou na výměnu.</p>'
          '<h2>Co dál</h2>'
          '<p>Při výběru vybavení se hodí průvodce <a href="/jak-vybrat-tenisovou-raketu/">jak vybrat tenisovou raketu</a> a přehled <a href="/tenisove-rakety/">tenisových raket</a>. Obuv na kurt najdete v kategorii <a href="/tenisova-obuv/">tenisová obuv</a>, doplňky a další vybavení pak v nadřazené kategorii <a href="/tenis/">tenis</a>. Pro podobné hry s raketou se podívejte na <a href="/padel/">padel</a>, <a href="/squash/">squash</a> a <a href="/badminton/">badminton</a>. Dětem se hodí také <a href="/detske-brusle-na-led/">dětské brusle na led</a> pro zimní sezonu. Nákup dokončíte u vybraného e-shopu.</p>',
    faq=[
        ('Jaký je rozdíl mezi tlakovými a bezetlakovými tenisovými míčky?', 'Tlakové mají živější odskok, ale po otevření postupně ztrácejí tlak. Bezetlakové drží odskok déle, jsou tvrdší a hodí se na trénink.'),
        ('Co znamená typ 1, 2 a 3 na tubě?', 'Označuje rychlost míče. Typ 1 je určen pro pomalé povrchy, typ 2 je standardní, typ 3 je pomalejší a větší a hodí se na rychlé povrchy nebo do výšky.'),
        ('Jaké míčky vybrat pro děti?', 'Podle věku a úrovně červené (stage 3), oranžové (stage 2) nebo zelené (stage 1). Pomalejší míč pomáhá dětem naučit se správnou techniku.'),
        ('Jak dlouho vydrží tlakový míček po otevření?', 'Záleží na hře a povrchu. Tlak postupně uniká, proto se pro turnaj používá nový míč a pro trénink se kupují odolnější nebo bezetlakové.'),
        ('Jsou míčky na tvrdý povrch jiné než na antuku?', 'Mají odolnější filc, protože se na tvrdém povrchu rychleji obrušuje. Na antuce se filc plní jemným prachem.'),
        ('Co znamená ITF schválené?', 'Míček splnil požadavky mezinárodní federace na velikost, hmotnost a odskok. Hodí se pro soutěže.'),
        ('Vyplatí se kyblík míčků?', 'Pro trénink a podavač ano, protože nabídne víc kusů pohromadě. Pro soutěžní hru je vhodnější tuba s tlakovými míčky.'),
        ('Jak uchovat tlakové míčky?', 'V uzavřené tubě, případně s tlakovou zátkou, v suchu a při pokojové teplotě.'),
        ('Dají se použít staré míčky ještě k něčemu?', 'Na nácvik servisu, pro hru se psem nebo na tlumení hluku pod židlemi. Pro skutečnou hru už mají málo tlaku.'),
        ('Který míček je vhodný na padel?', 'Padel používá vlastní míčky s nižším tlakem, které se od tenisových liší. Kupujte je podle označení padel.'),
    ])

# ------------------------------------------------------------------ palky-na-stolni-tenis
NEW['palky-na-stolni-tenis'] = dict(long=True,
    title='Pálka na stolní tenis – hotové i dřevo s potahy',
    desc='Pálka na stolní tenis: hotové pálky pro začátečníky, dřevo a potahy pro pokročilé. Rychlost, rotace, kontrola, tvar rukojeti. Porovnejte nabídky obchodů.',
    intro='<p><strong>Pálka na stolní tenis</strong> se skládá ze dřevěné desky a dvou potahů z gumy, které rozhodují o rychlosti, rotaci a kontrole míčku. Pro začátečníky a rodinnou hru stačí hotová pálka se slepenými potahy, kterou stačí vzít do ruky. Pokročilí hráči si deska a potahy vybírají zvlášť podle stylu hry.</p>'
          '<p>V kategorii najdete hotové pálky pro rodinný stůl, tréninkové a soutěžní modely, desky s různým počtem vrstev a samostatné potahy. Značky jako <a href="/znacka/butterfly/">Butterfly</a>, <a href="/znacka/joola/">Joola</a>, <a href="/znacka/donic/">Donic</a>, <a href="/znacka/sponeta/">Sponeta</a>, <a href="/znacka/stiga/">Stiga</a> nebo <a href="/znacka/spokey/">Spokey</a> nabízejí řady od rekreačních po turnajové. Stoly na hru najdete v kategorii <a href="/pingpongove-stoly/">pingpongové stoly</a>, u každého produktu porovnáte nabídky obchodů.</p>',
    guide='<h2>Hotová pálka, nebo dřevo a potahy</h2>'
          '<p>Hotová pálka přichází z továrny s již nalepenými potahy. Hodí se pro rodinnou hru, kroužek nebo začátek a rozdíly mezi modely se projeví hlavně v kvalitě dřeva a houbičky. Skládaná pálka znamená, že kupujete desku zvlášť a potahy zvlášť a lepíte je sami nebo v obchodě. Je to vhodné pro hráče, kteří trénují pravidelně a chtějí vlastnosti pálky upravit podle stylu hry.</p>'
          + T(['Varianta', 'Co dostanete', 'Pro koho'], [
              ['Hotová rekreační pálka', 'deska s nalepenými potahy', 'rodinná hra, dovolená, chata'],
              ['Hotová tréninková pálka', 'kvalitnější deska a potahy se silnější houbičkou', 'začátečníci v kroužku nebo klubu'],
              ['Deska bez potahů', 'dřevo různé rychlosti a vrstvení', 'hráči, kteří si pálku skládají sami'],
              ['Potahy', 'gumové listy s houbičkou pro lepení na desku', 'výměna opotřebovaných potahů'],
              ['Pálka s rukojetí a pouzdrem', 'sada včetně ochrany', 'dárek nebo turnajový začátek']]) +
          '<p>Hotové pálky mívají potahy slepené při výrobě, takže je hráč nemění. Pro soutěž v klubu se vyžaduje pálka schválená mezinárodní federací, na deskách a potazích se objevuje značka schválení. Zásadou je, že jedna strana potahu je červená a druhá černá, aby soupeř poznal, kterou stranou hráč míček zahrál. V popisu se orientujte podle toho, zda je pálka označena pro turnajové použití.</p>'
          '<h2>Rychlost, rotace a kontrola</h2>'
          '<p>Výrobci hodnotí vlastnosti pálky třemi parametry: rychlostí, rotací a kontrolou. Rychlost je schopnost pálky vyslat míček dopředu s menším úsilím. Rotace je schopnost dát míčku rotaci při úderu. Kontrola popisuje, jak předvídatelně míček reaguje na úder. Rychlé pálky jsou obvykle tvrdší a méně odpouštějí chyby, kontrolní jsou pomalejší a přesnější. Začátečníkům se obvykle doporučuje pálka s vyšší kontrolou, protože rychlost se neučí v prvních týdnech.</p>'
          '<p>Hodnocení výrobců nejsou srovnatelná mezi značkami, protože každá používá vlastní stupnici. Stejné číslo u dvou značek proto neznamená stejné vlastnosti. Použijte je tedy hlavně k porovnání modelů jedné řady nebo jedné značky. Stejný hráč také vnímá pálku různě podle síly a stylu úderu. Při výběru se hodí ptát trenéra nebo spoluhráče a zkoušet.</p>'
          '<h2>Deska: vrstvy, dřevo a vyvážení</h2>'
          '<p>Deska bývá slepená z několika vrstev dřeva, často z pěti nebo sedmi. Pětivrstvé desky jsou obvykle pružnější a mají větší kontrolu. Sedmivrstvé jsou tvrdší a rychlejší. Některé desky obsahují vložky z karbonu nebo jiných vláken, které zvyšují rychlost. Pro začátečníka stačí klasická dřevěná deska s kontrolou, protože vláknové desky vyžadují přesnější techniku. Hmotnost celé pálky se pohybuje v rozmezí, které zvládne hráč bez únavy předloktí, a těžší pálky se hůř ovládají.</p>'
          '<h2>Potahy: houbička a povrch</h2>'
          '<p>Potah se skládá ze silikonové houbičky a gumové vrstvy. Hrubý povrch s výstupky směrem ven (nopky ven) je nejběžnější a nejlépe se na něm tvoří rotace. Existují také potahy s nopky dovnitř nebo krátkými, které využívají obrany. Tloušťka houbičky ovlivňuje rychlost: tenčí poskytuje větší kontrolu, silnější více síly. Povrchy se časem opotřebují a ztrácejí přilnavost, proto je hráči po několika měsících pravidelného hraní vyměňují. Hotové pálky se slepenými potahy se musí vyměnit celé.</p>'
          '<h2>Tvary rukojeti</h2>'
          + T(['Rukojeť', 'Tvar', 'Komu se hodí'], [
              ['Anatomická (AN)', 'tvarovaná podle dlaně', 'pro držení „shakehand“ a pohodlný úchop'],
              ['Rovná (ST)', 'bez zúžení', 'pro hráče, kteří střídají polohy prstů'],
              ['Rozšířená (FL)', 'rozšířená ke konci', 'pro jistý úchop při silných úderech'],
              ['Kuželová (CON)', 'zužuje se směrem k desce', 'pro hráče, kteří potřebují přesný pocit']]) +
          '<p>Nejběžnější úchop se nazývá shakehand, tedy podání ruky. Pálka se drží jako při stisku ruky a obě strany se hrají forhendem a bekhendem. Druhý úchop je penholder, kdy se pálka drží jako pero a používá se hlavně v Asii. Tvar rukojeti sice nemění hru, ale mění pohodlí, proto jej nejlépe vyzkoušíte v ruce. Děti často potřebují menší nebo lehčí pálku a úchop se zvyšuje s věkem.</p>'
          '<h2>Značky a řady</h2>'
          '<p><a href="/znacka/butterfly/">Butterfly</a>, <a href="/znacka/joola/">Joola</a>, <a href="/znacka/donic/">Donic</a> a <a href="/znacka/stiga/">Stiga</a> jsou známé hlavně turnajovými deskami a potahy. <a href="/znacka/sponeta/">Sponeta</a> a <a href="/znacka/spokey/">Spokey</a> často nabízejí hotové pálky pro rodinnou hru a pro školy. Rozsah nabídky se mění, takže modelové řady a parametry vždy porovnejte přímo v popisu produktu.</p>'
          '<h2>Péče o pálku</h2>'
          '<p>Po hře pálku otřete jemně navlhčeným hadříkem, abyste odstranili prach a vlhkost. Čisticí prostředky nepoužívejte bez doporučení výrobce, protože mohou rozleptat houbičku. Pálku skladujte v pouzdře, v suchu a mimo přímé slunce a mráz. Potahy nedoporučujeme nechat v autě. Při opotřebení se objeví hladké místo na povrchu, které už rotaci nedrží.</p>'
          '<h2>Pro koho jakou pálku</h2>'
          '<ul><li><strong>Rodina a dovolená.</strong> Hotová pálka s kontrolou, obvykle sada dvou pálek s míčky.</li>'
          '<li><strong>Děti v kroužku.</strong> Lehčí pálka s pohodlnou rukojetí a potahy s kontrolou.</li>'
          '<li><strong>Začínající hráči v klubu.</strong> Hotová pálka schválená pro soutěže nebo jednoduchá skládaná pálka s pětivrstvou deskou.</li>'
          '<li><strong>Pokročilí.</strong> Deska a dva potahy zvlášť, podle stylu hry (útok, všestrannost, obrana).</li></ul>'
          '<h2>Co dál</h2>'
          '<p>K pálce patří stůl, který najdete v kategorii <a href="/pingpongove-stoly/">pingpongové stoly</a>, a míčky z nadřazené kategorie <a href="/stolni-tenis/">stolní tenis</a>. Pokud hrajete i jiné raketové sporty, podívejte se na <a href="/badminton/">badminton</a>, <a href="/tenis/">tenis</a> a <a href="/squash/">squash</a>. Rozdíly mezi raketami popisuje také průvodce <a href="/jak-vybrat-badmintonovou-raketu/">jak vybrat badmintonovou raketu</a>. Na detailu produktu porovnáte nabídky obchodů a nákup dokončíte přímo u prodejce.</p>',
    faq=[
        ('Jakou pálku na stolní tenis vybrat pro začátečníka?', 'Hotovou pálku s vyšší kontrolou a středně silnou houbičkou. Rychlé pálky se hodí až po zvládnutí základů.'),
        ('Čím se liší hotová pálka od skládané?', 'Hotová má potahy slepené z výroby, skládaná je deska a potahy zvlášť. Skládaná umožňuje přesnější nastavení vlastností.'),
        ('Co znamená rychlost, rotace a kontrola?', 'Rychlost je síla odrazu, rotace schopnost dát míčku rotaci a kontrola předvídatelnost odrazu. Hodnoty se mezi značkami liší.'),
        ('Kolik vrstev má mít deska?', 'Pětivrstvé desky bývají pružnější a vhodné pro kontrolu, sedmivrstvé tvrdší a rychlejší. Začátečníkům stačí klasické dřevo.'),
        ('Jaká rukojeť se hodí?', 'Anatomická je pohodlná pro většinu hráčů, rovná a rozšířená se liší tvarem. Nejlepší je vyzkoušet v ruce.'),
        ('Proč mají potahy dvě barvy?', 'Podle pravidel je jedna strana červená a druhá černá, aby soupeř poznal, kterou stranou byl míček zahrán.'),
        ('Kdy vyměnit potahy?', 'Když povrch ztratí přilnavost nebo se objeví hladká místa. Při pravidelné hře to bývá po několika měsících.'),
        ('Jak pečovat o pálku?', 'Otřít navlhčeným hadříkem, skladovat v pouzdře v suchu a nenechávat v autě. Čisticí prostředky používejte jen podle výrobce.'),
        ('Je pálka vhodná i pro děti?', 'Ano, jen by měla být lehká a mít pohodlnou rukojeť. U menších dětí vyzkoušejte, zda ji udrží jednou rukou.'),
        ('Můžu si potahy nalepit sám?', 'Ano, k tomu potřebujete lepidlo určené pro stolní tenis a přesný postup. Mnoho obchodů nabízí lepení jako službu.'),
    ])


# ------------------------------------------------------------------ extra sections (inserted before the closing "Co dál" section)
_EXTRA = {}
_EXTRA['detske-inline-brusle'] = (
    '<h2>Jak často dítě přerůstá brusle</h2>'
    '<p>Dětské chodidlo roste nepravidelně, někdy po půl roce nic, jindy o celou velikost za jedno léto. Proto se vyplatí na začátku sezony brusle vyzkoušet a zkontrolovat, zda se špička neopírá o skořepinu. Posuvný mechanismus je nutné po zvětšení pevně zajistit, jinak se rám za jízdy sám zkracuje. Dítě, které si na bruslích stěžuje na bolest, zpravidla nepotřebuje překonat nepohodlí, ale jinou velikost.</p>'
    '<h2>Kde dítě může jezdit</h2>'
    '<p>Pro první týdny jsou nejlepší hladké a rovné plochy, tedy asfaltové hřiště, parkoviště mimo provoz, cyklostezka s malým provozem nebo hala. Hrubý povrch, štěrk, mokrá dlažba a obrubníky jsou pro malá kolečka velká překážka. Při jízdě po společných stezkách děti musí brát ohled na chodce a cyklisty a dodržovat pravidla, která platí v místě. Rodiče si mohou před výletem udělat krátkou zkoušku, jak se dítě chová při brzdění a vyhýbání překážek.</p>'
    '<h2>Brusle jako sourozenecký majetek</h2>'
    '<p>V rodinách, kde brusle dědí mladší sourozenec, se vyplatí vybírat odolnější modely s vyměnitelnými kolečky a kvalitnějším rámem. Před předáním zkontrolujte vložku, přezky a stav ložisek, případně nahraďte opotřebovanou součástku. Vnitřní boty z textilu a pěny se dají vyprat podle návodu výrobce a dítě pak nastoupí do čistých bruslí.</p>',
)
_EXTRA['detske-brusle-na-led'] = (
    '<h2>Kde bruslit s dětmi</h2>'
    '<p>Nejjistější volbou je zimní stadion s veřejným bruslením, kde je led upravený a při rolbě pravidelně obnovovaný. Venkovní kluziště obvykle nabízejí hladký povrch, ale rychle se mění podle počasí. Přírodní led na rybnících a přehradách je pro děti největší riziko, protože o jeho únosnosti rozhodují místní podmínky. Rodiče by neměli dítě pouštět na neznámou plochu bez ověření a bez dohledu.</p>'
    '<h2>Brusle pro hokej a krasobruslení</h2>'
    '<p>Pokud dítě začíná chodit na hokej, potřebuje hokejové brusle s pevnějším kotníkem a rovným ostřím. Trenér obvykle poradí, kdy přejít z rekreačního páru na sportovní, a doporučí značku a velikost. Dívky a chlapci v krasobruslení používají vyšší bruslařskou botu a ostří se zoubkem, které pomáhá při skocích. Přechod na specializované brusle má smysl, jakmile dítě bruslí pravidelně.</p>'
    '<h2>Zahřátí a oblečení</h2>'
    '<p>Na stadionu je chladno, proto se dítě obléká do vrstev. Vhodné jsou tenké funkční spodní prádlo, mikina nebo flíska a větru odolná bunda. Na ruce patří rukavice, které chrání před studeným ledem při pádu. Kalhoty by neměly být příliš volné, aby se nezachytily o ostří. Po bruslení je dobré dítě převléct, protože mokré tělo chladne rychle.</p>'
    '<h2>Kdy jít na lekce</h2>'
    '<p>Kroužky bruslení pro děti nabízejí kluby, školy a zimní stadiony. Lekce pod vedením trenéra pomůže dítěti naučit se správný postoj, odrážení a brzdění snáz než samostatné zkoušení. Pro první hodiny většinou stačí rekreační brusle, trenér pak řekne, zda se vyplatí další investice.</p>'
    '<h2>Rozdíl mezi půjčením a vlastními bruslemi</h2>'
    '<p>Půjčovny na stadionech nabízejí brusle pro děti za poplatek za hodinu. Pro několik návštěv je to praktické řešení a dítě si vyzkouší, zda ho bruslení baví. Půjčené brusle ale bývají opotřebené a nemusí dobře sedět. Pokud děti chodí na led víckrát za sezonu, vlastní brusle s pohodlným střihem se obvykle vyplatí a dítě na nich bruslí jistěji.</p>',
)
_EXTRA['tenisove-micky'] = (
    '<h2>Jak se míček vyrábí</h2>'
    '<p>Jádro míčku tvoří dvě gumové polokoule slepené dohromady, které se pak obalí filcem. Filc je vyrobený z vlny a syntetických vláken a tvoří povrch, který určuje rychlost letu i opotřebení. Žlutá barva se používá kvůli viditelnosti. Přesný poměr materiálů se mezi značkami liší, proto se vyplatí spoléhat na popis určení, a ne na obecné tvrzení.</p>'
    '<h2>Jak poznat, že je míček na vyhození</h2>'
    '<p>Starý míček je nejčastěji znát podle hladkého, obroušeného filcu, ztráty odskoku a tvrdosti při stlačení. Pokud míček po dopadu z výše pasu nevyskočí aspoň do úrovně kolen, je na výměnu. U tlakových míčků je dobrou zkouškou i zvuk při úderu, který ztrácí svůj charakteristický třesk. Pravidelná výměna šetří ruku, protože zvadlý míček vyžaduje větší sílu.</p>'
    '<h2>Míčky pro různé úrovně</h2>'
    '<p>Hobby hráči, kteří hrají jednou týdně, mohou použít standardní tubu po třech kusech nebo bezetlakové míčky v síťce. Soutěžní hráči si kupují nové tuby na každý zápas a použité na trénink. Kluby a školy pořizují velká balení, ze kterých se míčky rozdělují mezi kurty. Pro učitele a trenéry jsou praktické košíky a podavače, které umožňují sbírat míčky bez ohýbání.</p>',
)
_EXTRA['palky-na-stolni-tenis'] = (
    '<h2>Jak vyzkoušet pálku</h2>'
    '<p>Pálku vezměte do ruky a několikrát s ní udělejte základní pohyb forhendu i bekhendu. Zkontrolujte, zda rukojeť sedí v dlani a pálka není příliš těžká na hlavě. Při hře u stolu poslouží zkouška s kamarádem, kdy si vyměníte pálky a porovnáte, jak se míček chová. Nákup po internetu je možný, když znáte podobný model nebo máte přesné parametry.</p>'
    '<h2>Míčky a stůl</h2>'
    '<p>Ke hře potřebujete míčky, které mají průměr 40 milimetrů, a rovný stůl se sítí. Pro rodinnou hru se vyplatí koupit pár kusů navíc, protože se snadno poškodí šlápnutím. Pro soutěže se používají míčky označené hvězdičkami, které odpovídají kvalitě. Zvolte tuhý a rovný stůl, na kterém míček odskakuje pravidelně, a dostatečný prostor kolem něj.</p>'
    '<h2>Jak se pálka mění s úrovní hráče</h2>'
    '<p>Začátečník často začíná na hotové pálce a po několika měsících pozná, co mu v ní chybí: větší rotaci, rychlost nebo jistotu. Pak se vyplatí přejít na skládanou pálku a vyměnit jen potahy. Změny provádějte postupně, nejlépe po poradě s trenérem, protože každá nová kombinace deska a potahy vyžaduje několik týdnů přivykání. Rychlá pálka, kterou hráč nezvládá, mu spíš uškodí než pomůže.</p>'
    '<h2>Dárek a rodinná sada</h2>'
    '<p>Jako dárek se osvědčují sady se dvěma pálkami, míčky a sítí. Pro děti volte lehčí pálky s kontrolou, aby je zaujala hra, ne frustrace z míčků, které létají mimo stůl. K pálce se hodí pouzdro, které chrání potahy při převozu.</p>',
)
for _k, (_x,) in ((k, v) for k, v in _EXTRA.items()):
    _g = NEW[_k]['guide']
    _i = _g.rindex('<h2>Co dál</h2>')
    NEW[_k]['guide'] = _g[:_i] + _x + _g[_i:]

_MORE = {
    'detske-brusle-na-led': '<h2>Kontrola před každou sezonou</h2><p>Na začátku zimy vyndejte brusle ze skladu a zkontrolujte, zda nejsou na ostří skvrny rzi, zda drží nýty a zda není prasklý jazyk boty. Dítěti je vyzkoušejte s tenkou ponožkou a ověřte, že se mezitím nezmenšila rezerva před prsty. Pokud je bota stále vhodná, stačí ostří nechat zkontrolovat a vyměnit tkaničky.</p>',
    'tenisove-micky': '<h2>Jak velké a těžké míčky jsou</h2><p>Standardní míček má průměr zhruba šest a půl centimetru a váží kolem šedesáti gramů. Dětské stage míčky jsou větší nebo měkčí a odskakují níž, takže se s nimi snáz hraje na kratším kurtu. Přesné rozměry a toleranci předepisují pravidla federace, a proto si u soutěžní hry ověřte označení na tubě. Pěnové míčky pro nejmenší jsou ještě měkčí a vhodné spíš pro hru v hale nebo v tělocvičně, kde nehrozí rychlé opotřebení o drsný povrch.</p><h2>Rozdíl oproti míčkům na padel a squash</h2><p>Padel se hraje s míčkem, který má o něco nižší tlak a menší odskok, aby se hodil na menší kurt se stěnami. Squashové míčky jsou malé a gumové, mají různé body podle rychlosti a hrají se v uzavřené hale. Tenisový míček se k těmto hrám nehodí, protože odskakuje jinak a poškozuje stěny. Při koupi proto sledujte označení pro příslušný sport, ať se vyhnete zbytečným omylům. U dětí a začátečníků navíc zvažte, zda místo koupě nové tuby nestačí zbytek z klubového košíku, který trenér rád půjčí na první hodiny.</p>',
    'palky-na-stolni-tenis': '<h2>Oficiální pravidla v kostce</h2><p>Soutěžní pálka musí mít desku z dřeva, jejíž většinu tvoří přírodní materiál, a potahy z povolených materiálů. Povrch musí být matný a barevně odlišený, jak popsáno výše. V klubové soutěži rozhodčí může pálku kontrolovat, proto je rozumné pořizovat vybavení s označením schválení mezinárodní federace. Pro rodinnou hru žádná pravidla neplatí, ale dobrý sed v ruce ano. Před koupí proto sledujte, zda popis uvádí určení pro soutěž nebo jen pro rekreační hru, a podle toho zvolte řadu.</p><h2>Jak často pálku měnit</h2><p>Deska vydrží roky, potahy podle intenzity hry několik měsíců až rok. Pokud hrajete jen občas, pálka vám zůstane stejná déle, ale guma stárne i ve skříni, protože schne a tvrdne. Pálku proto nenechávejte na topení a při převozu ji chraňte před slunečním svitem. Pokud potahy zesvětlají, vysychají nebo se na hraně začnou odlepovat, je čas na novou sadu a případně nové lepení.</p>',
}
for _k, _x in _MORE.items():
    _g = NEW[_k]['guide']
    _i = _g.rindex('<h2>Co dál</h2>')
    NEW[_k]['guide'] = _g[:_i] + _x + _g[_i:]
