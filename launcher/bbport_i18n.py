# SPDX-License-Identifier: GPL-2.0-or-later
"""Launcher translations. Russian text is the key; other languages are looked up by it.

ui_language in the launcher settings: "ru", "en", "fr" or "" (the system locale).
"""
import os

EN = {
    # Window, pages, buttons
    "Запустить": "Play",
    "Остановить": "Stop",
    "Настройки": "Settings",
    "Журнал": "Log",
    "Не удалось запустить: {}": "Could not start: {}",
    "\n— игра завершилась (код {}) —\n": "\n— the game exited (code {}) —\n",
    # Launcher language
    "Язык лаунчера": "Launcher language",
    "Как в системе": "System",
    "Применится после перезапуска лаунчера, пока игра запущена":
        "Applies after restarting the launcher while the game is running",
    # Game
    "Игра": "Game",
    "Папка игры (CUSA03173)": "Game folder (CUSA03173)",
    "Выбрать папку с eboot.bin": "Choose the folder with eboot.bin",
    "Открыть в файловом менеджере": "Open in the file manager",
    "Папка сохранений": "Saves folder",
    "Выбрать папку сохранений": "Choose the saves folder",
    "Вернуть папку по умолчанию": "Back to the default folder",
    "Язык системы": "System language",
    "По умолчанию: {}": "Default: {}",
    "Найдены сохранения": "Saves found",
    "Сохранений пока нет: игра создаст их здесь": "No saves yet: the game will create them here",
    "не выбрана": "not chosen",
    "Найден eboot.bin": "eboot.bin found",
    "Нет eboot.bin в папке": "No eboot.bin in the folder",
    "Папка игры (с eboot.bin)": "Game folder (with eboot.bin)",
    # Languages
    "Английский": "English",
    "Русский": "Russian",
    "Японский": "Japanese",
    "Французский": "French",
    "Испанский": "Spanish",
    "Немецкий": "German",
    "Итальянский": "Italian",
    # Mods
    "Моды": "Mods",
    "Распакуйте каждый мод в отдельную папку (с dvdroot_ps4 или сразу с chr/, parts/ и т. п.). "
    "При совпадении файлов побеждает мод ниже в списке. Применяется при запуске.":
        "Extract each mod into its own folder (with dvdroot_ps4, or chr/, parts/, ... directly). "
        "When files collide, the mod lower in the list wins. Applied at start.",
    "Загружать моды": "Load mods",
    "Папка модов": "Mods folder",
    "Выбрать папку модов": "Choose the mods folder",
    "Открыть папку модов": "Open the mods folder",
    "Обновить список": "Refresh the list",
    "Загрузить раньше": "Load earlier",
    "Загрузить позже": "Load later",
    "Модов нет": "No mods",
    # Patches
    "Сторонние патчи": "Third-party patches",
    "XML-патчи в формате shadPS4 для версии 01.09 из папки патчей. Применяются при запуске.":
        "shadPS4-format XML patches for version 01.09 from the patches folder. Applied at start.",
    "Папка патчей": "Patches folder",
    "Выбрать папку патчей": "Choose the patches folder",
    "Открыть папку патчей": "Open the patches folder",
    "Патчей нет": "No patches",
    "Автор: {}": "Author: {}",
    # Screen
    "Экран": "Display",
    "Разрешение вывода": "Output resolution",
    "Апскейлер дорисовывает кадр; Steam Deck — 720p": "The upscaler fills the frame; Steam Deck: 720p",
    "Полноэкранный режим": "Fullscreen",
    "Смена разрешения на лету": "Live resolution changes",
    "Без перезапуска, но медленнее на Steam Deck и старых GPU":
        "No restart needed, but slower on the Steam Deck and older GPUs",
    "Авто (по видеокарте)": "Auto (by GPU)",
    "Выключена (быстрее)": "Off (faster)",
    "Включена": "On",
    "Режим показа кадров": "Present mode",
    "Разрешить HDR": "Allow HDR",
    # Upscaler
    "Апскейлер": "Upscaler",
    "Хранится в bbport.ini; в игре меняется через меню (Insert или L3+R3)":
        "Stored in bbport.ini; in game, change it in the menu (Insert or L3+R3)",
    "TAA (нативное сглаживание)": "TAA (native anti-aliasing)",
    "Выключен": "Off",
    "Пресет": "Preset",
    "Резкость (RCAS)": "Sharpening (RCAS)",
    "Сила резкости": "Sharpness",
    "Векторы движения объектов": "Object motion vectors",
    "Меньше гостинга на персонажах; стоит около 10% FPS": "Less ghosting on characters; costs about 10% FPS",
    "Показывать FPS": "Show FPS",
    "Ассеты найдены": "Assets found",
    "Нет ассетов: tools/fetch_fsr4_assets.sh": "No assets: tools/fetch_fsr4_assets.sh",
    "Ассеты для выбранного режима найдены": "Assets for the selected mode found",
    "{}. Установите полный набор fsr4_411 в {}.": "{}. Install the full fsr4_411 set into {}.",
    "Сглаживание в разрешении вывода без модели FSR": "Anti-aliasing at the output resolution, no FSR model",
    "Нет или повреждён файл {}": "Missing or damaged file {}",
    # Effects
    "Эффекты игры": "Game effects",
    "Патчи игры, применяются при запуске": "Game patches, applied at start",
    "Детализация моделей": "Model detail",
    "Как в игре": "As in the game",
    "Максимальная (-2)": "Highest (-2)",
    "Ниже (1)": "Lower (1)",
    "Минимальная (2)": "Lowest (2)",
    "Хроматическая аберрация": "Chromatic aberration",
    "Глубина резкости (DoF)": "Depth of field (DoF)",
    "Размытие в движении": "Motion blur",
    "Затенение SSAO": "SSAO",
    "Собственное сглаживание игры": "The game's own anti-aliasing",
    "Тени от динамических источников": "Dynamic light shadows",
    "Отражения SSR (не было в игре)": "SSR reflections (not in the original game)",
    "Пропуск заставок при запуске": "Skip the intro videos",
    "Свободная камера (Cross + L3 / Space + Z)": "Free camera (Cross + L3 / Space + Z)",
    "Debug menu (левый touchpad / Tab; нужны шрифты)": "Debug menu (left touchpad / Tab; needs fonts)",
    "Установите DbgFont14h.ccm и DbgFont14h.tpf в dvdroot_ps4/font из мода Nexus #253":
        "Install DbgFont14h.ccm and DbgFont14h.tpf into dvdroot_ps4/font from Nexus mod #253",
    # Frame rate
    "Частота кадров": "Frame rate",
    "Режим": "Mode",
    "Какой патч частоты кадров применить к игре": "Which frame rate patch to apply to the game",
    "Без ограничения (патч; может зависнуть в конце заставки Викарии Амелии)":
        "Unlocked (patch; can freeze at the end of Vicar Amelia's intro)",
    "120 (рекомендуется)": "120 (recommended)",
    "30 (как на PS4)": "30 (as on PS4)",
    "Ограничение FPS": "FPS limit",
    "0 — по частоте экрана (не выше 120 Гц); укажите число, чтобы ограничить иначе":
        "0: the display refresh rate (up to 120 Hz); set a number for another limit",
    # Performance
    "Производительность": "Performance",
    "Двухстадийный конвейер GPU": "Two-stage GPU pipeline",
    "Быстрее на 20–30%; при нестабильности выключите": "20–30% faster; turn off if unstable",
    "Авто (8+ потоков)": "Auto (8+ threads)",
    "Включён": "On",
    "Выключен (стабильнее)": "Off (more stable)",
    "Чтение данных GPU процессором": "GPU data readbacks by the CPU",
    "Relaxed (по умолчанию)": "Relaxed (default)",
    "Выключены": "Off",
    # Developer
    "Для разработчика": "Developer",
    "Статистика кадров в журнале": "Frame statistics in the log",
    "Профиль GPU в журнале": "GPU profile in the log",
    "Слои валидации Vulkan": "Vulkan validation layers",
    "Сильно замедляет": "Much slower",
    "Доп. переменные (ИМЯ=значение через пробел)": "Extra variables (NAME=value, space-separated)",
}

FR = {
    # Window, pages, buttons
    "Запустить": "Lancer", "Остановить": "Arrêter", "Настройки": "Paramètres", "Журнал": "Journal",
    "Не удалось запустить: {}": "Échec du lancement : {}",
    "\n— игра завершилась (код {}) —\n": "\n— le jeu s’est fermé (code {}) —\n",
    # Launcher language
    "Язык лаунчера": "Langue du lanceur", "Как в системе": "Langue du système",
    "Применится после перезапуска лаунчера, пока игра запущена":
        "S’appliquera au prochain démarrage du lanceur, même si le jeu est ouvert",
    # Game
    "Игра": "Jeu", "Папка игры (CUSA03173)": "Dossier du jeu (CUSA03173)",
    "Выбрать папку с eboot.bin": "Choisir le dossier contenant eboot.bin",
    "Открыть в файловом менеджере": "Ouvrir dans le gestionnaire de fichiers",
    "Папка сохранений": "Dossier des sauvegardes",
    "Выбрать папку сохранений": "Choisir le dossier des sauvegardes",
    "Вернуть папку по умолчанию": "Rétablir le dossier par défaut",
    "Язык системы": "Langue du jeu", "По умолчанию: {}": "Par défaut : {}",
    "Найдены сохранения": "Sauvegardes trouvées",
    "Сохранений пока нет: игра создаст их здесь":
        "Aucune sauvegarde pour le moment : le jeu les créera ici",
    "не выбрана": "non sélectionné", "Найден eboot.bin": "eboot.bin trouvé",
    "Нет eboot.bin в папке": "Aucun eboot.bin dans ce dossier",
    "Папка игры (с eboot.bin)": "Dossier du jeu (avec eboot.bin)",
    # Languages
    "Английский": "Anglais", "Русский": "Russe", "Японский": "Japonais",
    "Французский": "Français", "Испанский": "Espagnol", "Немецкий": "Allemand",
    "Итальянский": "Italien",
    # Mods
    "Моды": "Mods",
    "Распакуйте каждый мод в отдельную папку (с dvdroot_ps4 или сразу с chr/, parts/ и т. п.). "
    "При совпадении файлов побеждает мод ниже в списке. Применяется при запуске.":
        "Décompressez chaque mod dans son propre dossier (avec dvdroot_ps4, ou directement chr/, "
        "parts/, etc.). En cas de doublon, le mod le plus bas dans la liste est prioritaire. "
        "Les mods sont appliqués au lancement.",
    "Загружать моды": "Charger les mods", "Папка модов": "Dossier des mods",
    "Выбрать папку модов": "Choisir le dossier des mods", "Открыть папку модов": "Ouvrir le dossier des mods",
    "Обновить список": "Actualiser la liste", "Загрузить раньше": "Monter dans la liste",
    "Загрузить позже": "Descendre dans la liste", "Модов нет": "Aucun mod",
    # Patches
    "Сторонние патчи": "Correctifs tiers",
    "XML-патчи в формате shadPS4 для версии 01.09 из папки патчей. Применяются при запуске.":
        "Correctifs XML au format shadPS4 pour la version 01.09, depuis le dossier des correctifs. "
        "Ils sont appliqués au lancement.",
    "Папка патчей": "Dossier des correctifs", "Выбрать папку патчей": "Choisir le dossier des correctifs",
    "Открыть папку патчей": "Ouvrir le dossier des correctifs", "Патчей нет": "Aucun correctif",
    "Автор: {}": "Auteur : {}",
    # Screen
    "Экран": "Affichage", "Разрешение вывода": "Résolution de sortie",
    "Апскейлер дорисовывает кадр; Steam Deck — 720p": "L’upscaler complète l’image ; Steam Deck : 720p",
    "Полноэкранный режим": "Plein écran", "Смена разрешения на лету": "Changer la résolution en jeu",
    "Без перезапуска, но медленнее на Steam Deck и старых GPU":
        "Sans redémarrage, mais plus lent sur Steam Deck et les anciens GPU",
    "Авто (по видеокарте)": "Automatique (selon le GPU)", "Выключена (быстрее)": "Désactivée (plus rapide)",
    "Включена": "Activée", "Режим показа кадров": "Mode de présentation", "Разрешить HDR": "Autoriser le HDR",
    # Upscaler
    "Апскейлер": "Upscaler",
    "Хранится в bbport.ini; в игре меняется через меню (Insert или L3+R3)":
        "Enregistré dans bbport.ini ; modifiable en jeu dans le menu (Inser ou L3+R3)",
    "TAA (нативное сглаживание)": "TAA (anticrénelage natif)", "Выключен": "Désactivé",
    "Пресет": "Préréglage", "Резкость (RCAS)": "Netteté (RCAS)", "Сила резкости": "Intensité de la netteté",
    "Векторы движения объектов": "Vecteurs de mouvement des objets",
    "Меньше гостинга на персонажах; стоит около 10% FPS":
        "Moins d’images fantômes sur les personnages ; coûte environ 10 % de FPS",
    "Показывать FPS": "Afficher les FPS", "Ассеты найдены": "Ressources trouvées",
    "Нет ассетов: tools/fetch_fsr4_assets.sh": "Ressources absentes : tools/fetch_fsr4_assets.sh",
    "Ассеты для выбранного режима найдены": "Ressources du mode sélectionné trouvées",
    "{}. Установите полный набор fsr4_411 в {}.": "{}. Installez le jeu complet de fichiers fsr4_411 dans {}.",
    "Сглаживание в разрешении вывода без модели FSR":
        "Anticrénelage à la résolution de sortie, sans modèle FSR",
    "Нет или повреждён файл {}": "Fichier absent ou endommagé : {}",
    # Effects
    "Эффекты игры": "Effets du jeu", "Патчи игры, применяются при запуске": "Correctifs appliqués au lancement du jeu",
    "Детализация моделей": "Niveau de détail des modèles", "Как в игре": "Valeur du jeu",
    "Максимальная (-2)": "Maximum (-2)", "Ниже (1)": "Réduit (1)", "Минимальная (2)": "Minimum (2)",
    "Хроматическая аберрация": "Aberration chromatique", "Глубина резкости (DoF)": "Profondeur de champ (DoF)",
    "Размытие в движении": "Flou de mouvement", "Затенение SSAO": "Occlusion ambiante SSAO",
    "Собственное сглаживание игры": "Anticrénelage du jeu",
    "Тени от динамических источников": "Ombres des lumières dynamiques",
    "Отражения SSR (не было в игре)": "Reflets SSR (absents du jeu original)",
    "Пропуск заставок при запуске": "Passer les vidéos d’introduction",
    "Свободная камера (Cross + L3 / Space + Z)": "Caméra libre (Croix + L3 / Espace + Z)",
    "Debug menu (левый touchpad / Tab; нужны шрифты)": "Menu de débogage (pavé tactile gauche / Tab ; polices requises)",
    "Установите DbgFont14h.ccm и DbgFont14h.tpf в dvdroot_ps4/font из мода Nexus #253":
        "Installez DbgFont14h.ccm et DbgFont14h.tpf dans dvdroot_ps4/font depuis le mod Nexus n° 253",
    # Frame rate
    "Частота кадров": "Fréquence d’images", "Режим": "Mode",
    "Какой патч частоты кадров применить к игре": "Choisir le correctif de fréquence d’images à appliquer au jeu",
    "Без ограничения (патч; может зависнуть в конце заставки Викарии Амелии)":
        "Sans limite (correctif ; risque de blocage à la fin de l’introduction de Vicaire Amelia)",
    "120 (рекомендуется)": "120 (recommandé)", "30 (как на PS4)": "30 (comme sur PS4)",
    "Ограничение FPS": "Limite de FPS",
    "0 — по частоте экрана (не выше 120 Гц); укажите число, чтобы ограничить иначе":
        "0 : fréquence de l’écran (120 Hz max) ; indiquez une valeur pour choisir une autre limite",
    # Performance
    "Производительность": "Performances", "Двухстадийный конвейер GPU": "Pipeline GPU en deux étapes",
    "Быстрее на 20–30%; при нестабильности выключите":
        "20 à 30 % plus rapide ; désactivez cette option en cas d’instabilité",
    "Авто (8+ потоков)": "Automatique (8 threads ou plus)", "Включён": "Activé",
    "Выключен (стабильнее)": "Désactivé (plus stable)",
    "Чтение данных GPU процессором": "Lecture des données GPU par le processeur",
    "Relaxed (по умолчанию)": "Relaxed (par défaut)", "Выключены": "Désactivées",
    # Developer
    "Для разработчика": "Développeur", "Статистика кадров в журнале": "Statistiques des images dans le journal",
    "Профиль GPU в журнале": "Profil GPU dans le journal", "Слои валидации Vulkan": "Couches de validation Vulkan",
    "Сильно замедляет": "Ralentit fortement",
    "Доп. переменные (ИМЯ=значение через пробел)":
        "Variables supplémentaires (NOM=valeur, séparées par des espaces)",
}


def system_language():
    for key in ("LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE"):
        value = os.environ.get(key, "")
        if value:
            locale = value.lower()
            if locale.startswith("ru"):
                return "ru"
            if locale.startswith("fr"):
                return "fr"
            return "en"
    return "en"


_language = "ru"


def set_language(choice):
    """choice: "ru", "en", "fr" or "" (the system's)."""
    global _language
    _language = choice if choice in ("ru", "en", "fr") else system_language()


def language():
    return _language


def tr(text):
    if _language == "en":
        return EN.get(text, text)
    if _language == "fr":
        return FR.get(text, text)
    return text
