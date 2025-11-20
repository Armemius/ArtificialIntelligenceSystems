/* База знаний на основе лора Warhammer 40,000 */

faction(imperium_of_man).     /* Империум Человечества - основная человеческая фракция */
faction(chaos_space_marines). /* Космодесант Хаоса - падшие space marines */
faction(orks).                /* Орки - варварская раса, любящая войну */
faction(eldar).               /* Эльдар - древняя раса с псионическими способностями */
faction(tau).                 /* Тау - технологически продвинутая империя */
faction(necrons).             /* Некроны - древние роботы, пробудившиеся от спячки */
faction(tyranids).            /* Тираниды - инопланетные захватчики, поглощающие биомассу */
faction(dark_eldar).          /* Темные Эльдар - садистские пираты из Комморрага */
faction(sisters_of_battle).   /* Сестры Битвы - воинствующие монахини Империума */
faction(space_marines).       /* Космодесант - элитные воины Империума */
faction(imperial_guard).      /* Имперская Гвардия - массовые войска Империума */
faction(inquisition).         /* Инквизиция - тайные агенты, борющиеся с ересью */
faction(chaos_daemons).       /* Демоны Хаоса - сверхъестественные существа из Варпа */
faction(genestealer_cults).   /* Культы Генокрадов - скрытые культы тиранидов */
faction(adeptus_mechanicus).  /* Адептус Механикус - культ машин Империума */
faction(knights).             /* Рыцари - гигантские мехи Империума */
faction(harlequins).          /* Арлекины - эльдарские акробаты и воины */
faction(chaos_gods).          /* Боги Хаоса - сущности Варпа */
faction(emperor).             /* Император - бог-машина Империума */
faction(primarchs).           /* Примархи - генетические отцы space marines */
faction(craftworlds).         /* Миры-Корабли - дома эльдар */
faction(webway).              /* Паутина - древняя сеть порталов эльдар */
faction(warp).                /* Варп - измерение хаоса и псионики */
faction(hive_fleets).         /* Флоты-Ульи - армады тиранидов */

xenos_threat(orks).
xenos_threat(tyranids).
xenos_threat(eldar).

enemy(imperium_of_man, chaos_space_marines).    /* Империум враг Космодесанта Хаоса */
enemy(imperium_of_man, orks).                   /* Империум враг Орков */
enemy(eldar, necrons).                          /* Эльдар враги Некронов (древняя война) */
ally(eldar, harlequins).                        /* Эльдар союзники Арлекинов */
leader(imperium_of_man, emperor).               /* Лидер Империума - Император */
leader(chaos_space_marines, abaddon).           /* Лидер Космодесанта Хаоса - Абаддон */
belongs_to(space_marines, imperium_of_man).     /* Космодесант принадлежит Империуму */
belongs_to(sisters_of_battle, imperium_of_man). /* Сестры Битвы принадлежат Империуму */
worships(chaos_space_marines, chaos_gods).      /* Космодесант Хаоса поклоняется Богам Хаоса */
uses_technology(tau, advanced_ai).              /* Тау используют продвинутый ИИ */
inhabits(eldar, craftworlds).                   /* Эльдар обитают в Мирах-Кораблях */
invades(tyranids, planets).                     /* Тираниды вторгаются на планеты */
controls(necrons, star_gods).                   /* Некроны контролируются Звездными Богами */
fights_for(imperial_guard, imperium_of_man).    /* Имперская Гвардия сражается за Империум */

/* Фракция является еретической, если она поклоняется Богам Хаоса */
is_heretic(Faction) :-
    worships(Faction, chaos_gods).

/* Две фракции - враги, если одна враг другой (симметрия) */
are_enemies(X, Y) :-
    enemy(X, Y);
    enemy(Y, X).

/* Фракция сильна в технологиях, если она использует продвинутый ИИ или контролирует Звездных Богов */
strong_in_tech(Faction) :-
    uses_technology(Faction, advanced_ai);
    controls(Faction, star_gods).

/* Фракция связана с Варпом, если она - Демоны Хаоса или поклоняется Богам Хаоса */
warp_related(Faction) :-
    faction(chaos_daemons);
    worships(Faction, chaos_gods).

/* Фракция - часть Империума, если принадлежит Империуму или сражается за него */
part_of_imperium(Faction) :-
    belongs_to(Faction, imperium_of_man);
    fights_for(Faction, imperium_of_man).
