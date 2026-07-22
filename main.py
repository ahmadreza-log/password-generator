#!/usr/bin/env python3
"""
Password Generator Pro (OOP + Questionary)
A feature-rich password generator using object-oriented design
and an interactive terminal UI powered by questionary.
All class names are single words for clarity.
"""

import secrets
import string
import argparse
import sys
import math
from typing import List, Tuple, Optional

# Attempt to import questionary – required for the interactive menu.
try:
    import questionary
except ImportError:
    print(
        "The 'questionary' package is required for the interactive menu.\n"
        "Install it with: pip install questionary"
    )
    sys.exit(1)

# ---------- Constants ----------
LOWERCASE = string.ascii_lowercase  # a-z
UPPERCASE = string.ascii_uppercase  # A-Z
DIGITS = string.digits  # 0-9
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?/~`"  # Special characters

# Characters that can cause confusion when reading/writing
AMBIGUOUS = "Il1O0oB8S5Z2G6"

# A curated list of 500 common English words for passphrase generation
WORDS = [
    "abandon",
    "ability",
    "able",
    "about",
    "above",
    "absent",
    "absorb",
    "abstract",
    "abuse",
    "academic",
    "accept",
    "access",
    "accident",
    "account",
    "achieve",
    "acid",
    "acquire",
    "across",
    "act",
    "action",
    "active",
    "activity",
    "actor",
    "actress",
    "actual",
    "adapt",
    "add",
    "address",
    "adjust",
    "admit",
    "adult",
    "advance",
    "advice",
    "affair",
    "affect",
    "afford",
    "afraid",
    "after",
    "again",
    "age",
    "agent",
    "agree",
    "ahead",
    "aid",
    "aim",
    "air",
    "aircraft",
    "airline",
    "airport",
    "alarm",
    "album",
    "alert",
    "alien",
    "allow",
    "almost",
    "alone",
    "along",
    "already",
    "also",
    "alter",
    "always",
    "amount",
    "analyze",
    "ancient",
    "anger",
    "angle",
    "angry",
    "animal",
    "annual",
    "another",
    "answer",
    "ant",
    "anxiety",
    "anyone",
    "apart",
    "apple",
    "apply",
    "area",
    "argue",
    "arm",
    "army",
    "around",
    "art",
    "article",
    "aside",
    "aspect",
    "assault",
    "asset",
    "assist",
    "assume",
    "attack",
    "attend",
    "author",
    "auto",
    "autumn",
    "average",
    "avoid",
    "awake",
    "award",
    "aware",
    "baby",
    "back",
    "bad",
    "bag",
    "bake",
    "ball",
    "banana",
    "bank",
    "bar",
    "barely",
    "barrel",
    "base",
    "basic",
    "basis",
    "basket",
    "bath",
    "battle",
    "beach",
    "bean",
    "bear",
    "beat",
    "beauty",
    "bedroom",
    "beer",
    "begin",
    "behavior",
    "being",
    "believe",
    "bell",
    "belong",
    "below",
    "belt",
    "bench",
    "best",
    "better",
    "beyond",
    "bike",
    "bill",
    "bind",
    "bird",
    "birth",
    "bitter",
    "black",
    "blame",
    "blank",
    "blast",
    "bleed",
    "blind",
    "block",
    "blood",
    "blow",
    "blue",
    "board",
    "boat",
    "body",
    "bomb",
    "bone",
    "book",
    "boost",
    "boot",
    "border",
    "born",
    "boss",
    "bother",
    "bottle",
    "bottom",
    "box",
    "boy",
    "brain",
    "brake",
    "branch",
    "brand",
    "brave",
    "bread",
    "break",
    "breath",
    "breed",
    "brick",
    "bridge",
    "brief",
    "bright",
    "broad",
    "broker",
    "bronze",
    "brother",
    "brown",
    "brush",
    "buddy",
    "budget",
    "bug",
    "build",
    "bullet",
    "bunch",
    "burn",
    "bus",
    "business",
    "butter",
    "button",
    "buyer",
    "cabin",
    "cable",
    "cake",
    "call",
    "calm",
    "camera",
    "camp",
    "cancer",
    "candle",
    "candy",
    "captain",
    "carbon",
    "card",
    "career",
    "carpet",
    "carry",
    "case",
    "cash",
    "castle",
    "catch",
    "cause",
    "ceiling",
    "center",
    "chain",
    "chair",
    "cheap",
    "cheese",
    "chef",
    "cherry",
    "chest",
    "chicken",
    "chief",
    "child",
    "china",
    "chip",
    "chocolate",
    "church",
    "circle",
    "citizen",
    "city",
    "claim",
    "classic",
    "clean",
    "clear",
    "climb",
    "clock",
    "close",
    "cloth",
    "cloud",
    "coach",
    "coast",
    "coffee",
    "cold",
    "college",
    "color",
    "comedy",
    "comfort",
    "common",
    "company",
    "compare",
    "complex",
    "concern",
    "concert",
    "connect",
    "constant",
    "context",
    "control",
    "convert",
    "cook",
    "cool",
    "copy",
    "corn",
    "corner",
    "correct",
    "cost",
    "cotton",
    "couch",
    "count",
    "county",
    "couple",
    "course",
    "cousin",
    "cover",
    "crack",
    "crash",
    "crazy",
    "cream",
    "create",
    "credit",
    "crisis",
    "cross",
    "crowd",
    "crucial",
    "crush",
    "cry",
    "culture",
    "cup",
    "curious",
    "current",
    "curve",
    "cute",
    "cycle",
    "dad",
    "damage",
    "dance",
    "danger",
    "dark",
    "data",
    "date",
    "day",
    "dead",
    "deal",
    "death",
    "debate",
    "debt",
    "decade",
    "decision",
    "deep",
    "deer",
    "defense",
    "define",
    "degree",
    "delay",
    "delete",
    "demand",
    "denial",
    "depart",
    "depend",
    "deposit",
    "describe",
    "desert",
    "design",
    "detail",
    "detect",
    "develop",
    "device",
    "devil",
    "diamond",
    "diet",
    "digital",
    "dinner",
    "director",
    "dirt",
    "disaster",
    "disc",
    "discount",
    "disease",
    "dish",
    "dismiss",
    "display",
    "distance",
    "distinct",
    "district",
    "divide",
    "doctor",
    "document",
    "dog",
    "dollar",
    "donate",
    "door",
    "double",
    "doubt",
    "dozen",
    "draft",
    "drag",
    "drama",
    "drawer",
    "dream",
    "dress",
    "drink",
    "drive",
    "drop",
    "dry",
    "dump",
    "during",
    "dust",
    "duty",
    "eager",
    "ear",
    "early",
    "earn",
    "earth",
    "ease",
    "east",
    "easy",
    "edge",
    "editor",
    "educate",
    "effect",
    "effort",
    "egg",
    "either",
    "elder",
    "elect",
    "elephant",
    "elite",
    "email",
    "emerge",
    "emotion",
    "empire",
    "employ",
    "empty",
    "enable",
    "enemy",
    "energy",
    "engage",
    "engine",
    "enhance",
    "enormous",
    "enough",
    "ensure",
    "enter",
    "entire",
    "entry",
    "envelope",
    "episode",
    "equal",
    "error",
    "escape",
    "essay",
    "estate",
    "event",
    "evidence",
    "exact",
    "exam",
    "excite",
    "excuse",
    "exercise",
    "exhibit",
    "exist",
    "expand",
    "expect",
    "expert",
    "explain",
    "explore",
    "export",
    "expose",
    "extend",
    "extra",
    "eye",
    "fabric",
    "face",
    "factor",
    "faint",
    "fair",
    "faith",
    "fall",
    "false",
    "family",
    "famous",
    "fan",
    "fancy",
    "far",
    "farm",
    "fashion",
    "fat",
    "fatal",
    "father",
    "fault",
    "fear",
    "feast",
    "feather",
    "feature",
    "federal",
    "feed",
    "female",
    "fence",
    "festival",
    "fetch",
    "fever",
    "fiber",
    "fiction",
    "field",
    "figure",
    "final",
    "finance",
    "finding",
    "finger",
    "finish",
    "fire",
    "firm",
    "first",
    "fish",
    "fitness",
    "flame",
    "flash",
    "flat",
    "flavor",
    "flee",
    "flesh",
    "flight",
    "flock",
    "floor",
    "flour",
    "flower",
    "fluid",
    "fly",
    "focus",
    "fog",
    "fold",
    "folk",
    "follow",
    "food",
    "fool",
    "foot",
    "force",
    "forest",
    "forget",
    "fork",
    "form",
    "format",
    "fortune",
    "forward",
    "found",
    "frame",
    "freedom",
    "freeze",
    "fresh",
    "friend",
    "fright",
    "front",
    "fruit",
    "fuel",
    "function",
    "funny",
    "future",
    "gain",
    "galaxy",
    "gallery",
    "game",
    "gang",
    "garage",
    "garden",
    "garlic",
    "gas",
    "gate",
    "gather",
    "gaze",
    "gear",
    "gene",
    "general",
    "genius",
    "genuine",
    "gesture",
    "ghost",
    "giant",
    "gift",
    "girl",
    "give",
    "glad",
    "glance",
    "glass",
    "globe",
    "gloom",
    "glory",
    "glove",
    "gold",
    "golf",
    "good",
    "goose",
    "gossip",
    "govern",
    "grab",
    "grace",
    "grade",
    "grain",
    "grand",
    "grant",
    "grass",
    "grave",
    "great",
    "green",
    "grocery",
    "ground",
    "group",
    "growth",
    "guard",
    "guess",
    "guest",
    "guide",
    "guitar",
    "gun",
    "guy",
    "gym",
    "habit",
    "hair",
    "half",
    "hall",
    "hand",
    "handle",
    "happen",
    "happy",
    "harbor",
    "hard",
    "harm",
    "hat",
    "hate",
    "have",
    "head",
    "health",
    "hear",
    "heart",
    "heat",
    "heaven",
    "heavy",
    "height",
    "hello",
    "help",
    "hence",
    "here",
    "hero",
    "hide",
    "high",
    "hill",
    "hint",
    "hire",
    "history",
    "hobby",
    "hold",
    "hole",
    "holiday",
    "home",
    "honest",
    "honor",
    "hook",
    "hope",
    "horn",
    "horror",
    "horse",
    "hospital",
    "host",
    "hotel",
    "hour",
    "house",
    "huge",
    "human",
    "humor",
    "hunt",
    "hurry",
    "hurt",
    "husband",
    "ice",
    "idea",
    "ignore",
    "image",
    "immune",
    "impact",
    "import",
    "impose",
    "improve",
    "impulse",
    "inch",
    "include",
    "income",
    "indeed",
    "index",
    "indoor",
    "industry",
    "infant",
    "injury",
    "inner",
    "insect",
    "inside",
    "install",
    "instant",
    "instead",
    "insure",
    "intact",
    "interest",
    "into",
    "invest",
    "invite",
    "iron",
    "island",
    "issue",
    "item",
    "jacket",
    "jail",
    "jam",
    "jar",
    "jaw",
    "jazz",
    "jeans",
    "jelly",
    "jet",
    "jewel",
    "join",
    "joke",
    "journal",
    "joy",
    "judge",
    "juice",
    "jump",
    "jungle",
    "junior",
    "jury",
    "just",
    "keen",
    "keep",
    "key",
    "kick",
    "kid",
    "kill",
    "kind",
    "king",
    "kitchen",
    "knee",
    "knife",
    "knock",
    "know",
    "label",
    "labor",
    "lack",
    "lady",
    "lake",
    "lamp",
    "land",
    "language",
    "large",
    "laser",
    "last",
    "later",
    "laugh",
    "launch",
    "law",
    "lawyer",
    "layer",
    "lead",
    "leaf",
    "league",
    "lean",
    "learn",
    "leather",
    "leave",
    "lecture",
    "legal",
    "lemon",
    "length",
    "lesson",
    "letter",
    "level",
    "library",
    "license",
    "life",
    "light",
    "limit",
    "lion",
    "list",
    "listen",
    "little",
    "live",
    "loan",
    "lobby",
    "local",
    "lock",
    "log",
    "logic",
    "logo",
    "long",
    "look",
    "loose",
    "lord",
    "lose",
    "loss",
    "loud",
    "love",
    "low",
    "luck",
    "lunch",
    "lung",
    "machinery",
    "mad",
    "magazine",
    "magic",
    "magnet",
    "main",
    "major",
    "make",
    "male",
    "manage",
    "manner",
    "manual",
    "many",
    "map",
    "march",
    "mark",
    "market",
    "marry",
    "mask",
    "mass",
    "master",
    "match",
    "mate",
    "material",
    "math",
    "matter",
    "maximum",
    "maybe",
    "meal",
    "meaning",
    "measure",
    "meat",
    "media",
    "medical",
    "medium",
    "member",
    "memory",
    "mental",
    "mention",
    "mercy",
    "merge",
    "mess",
    "metal",
    "method",
    "middle",
    "might",
    "mile",
    "military",
    "milk",
    "million",
    "mind",
    "mine",
    "minister",
    "minor",
    "minute",
    "mirror",
    "miss",
    "mission",
    "mist",
    "mobile",
    "model",
    "modern",
    "modest",
    "mom",
    "moment",
    "money",
    "monitor",
    "month",
    "mood",
    "moon",
    "moral",
    "more",
    "morning",
    "most",
    "mother",
    "motion",
    "motor",
    "mount",
    "mouse",
    "mouth",
    "move",
    "movie",
    "muscle",
    "museum",
    "music",
    "mystery",
    "myth",
    "nail",
    "name",
    "narrow",
    "nation",
    "native",
    "natural",
    "nature",
    "navy",
    "near",
    "necessary",
    "neck",
    "need",
    "negative",
    "neighbor",
    "nerve",
    "network",
    "never",
    "new",
    "news",
    "next",
    "nice",
    "night",
    "noise",
    "none",
    "normal",
    "north",
    "nose",
    "note",
    "notion",
    "novel",
    "now",
    "number",
    "nurse",
    "nut",
    "oak",
    "obey",
    "object",
    "obvious",
    "occasion",
    "ocean",
    "odd",
    "offense",
    "offer",
    "office",
    "often",
    "oil",
    "old",
    "once",
    "online",
    "only",
    "open",
    "opera",
    "opinion",
    "orange",
    "order",
    "organ",
    "origin",
    "other",
    "outcome",
    "outfit",
    "output",
    "outside",
    "oven",
    "over",
    "own",
    "owner",
    "oxygen",
    "pack",
    "package",
    "page",
    "pain",
    "paint",
    "pair",
    "palace",
    "pale",
    "pan",
    "panel",
    "panic",
    "paper",
    "parent",
    "park",
    "part",
    "partner",
    "party",
    "pass",
    "passage",
    "passion",
    "past",
    "patch",
    "path",
    "patient",
    "pattern",
    "pause",
    "pay",
    "peace",
    "peak",
    "peanut",
    "pearl",
    "peasant",
    "penalty",
    "pencil",
    "people",
    "pepper",
    "perfect",
    "period",
    "permit",
    "person",
    "pet",
    "phase",
    "phoenix",
    "photo",
    "phrase",
    "physics",
    "piano",
    "pick",
    "picture",
    "piece",
    "pig",
    "pile",
    "pilot",
    "pine",
    "pink",
    "pioneer",
    "pipe",
    "pitch",
    "pizza",
    "place",
    "plain",
    "plan",
    "plane",
    "planet",
    "plant",
    "plastic",
    "plate",
    "play",
    "please",
    "pledge",
    "plenty",
    "plot",
    "plus",
    "pocket",
    "poem",
    "poet",
    "point",
    "poison",
    "police",
    "policy",
    "polite",
    "pool",
    "poor",
    "popular",
    "port",
    "pose",
    "position",
    "positive",
    "post",
    "potato",
    "pound",
    "power",
    "pray",
    "precious",
    "prepare",
    "present",
    "press",
    "pretty",
    "price",
    "pride",
    "primary",
    "prime",
    "prince",
    "print",
    "prior",
    "prison",
    "private",
    "prize",
    "problem",
    "process",
    "produce",
    "profile",
    "profit",
    "program",
    "project",
    "proof",
    "protect",
    "proud",
    "provide",
    "public",
    "pump",
    "punch",
    "pupil",
    "pure",
    "purple",
    "push",
    "put",
    "puzzle",
    "qualify",
    "quality",
    "quantum",
    "quarter",
    "queen",
    "quest",
    "quick",
    "quiet",
    "quit",
    "quote",
    "rabbit",
    "race",
    "radio",
    "rail",
    "rain",
    "raise",
    "range",
    "rapid",
    "rare",
    "rate",
    "rather",
    "ratio",
    "raw",
    "reach",
    "react",
    "ready",
    "real",
    "reason",
    "rebel",
    "recent",
    "recipe",
    "record",
    "reduce",
    "reflect",
    "region",
    "relate",
    "release",
    "remain",
    "remark",
    "remote",
    "remove",
    "rent",
    "repair",
    "replace",
    "reply",
    "report",
    "request",
    "rescue",
    "research",
    "resist",
    "resolve",
    "resource",
    "rest",
    "result",
    "retail",
    "retire",
    "return",
    "reveal",
    "review",
    "revolution",
    "reward",
    "rhythm",
    "rice",
    "rich",
    "ride",
    "rifle",
    "right",
    "ring",
    "riot",
    "rise",
    "risk",
    "river",
    "road",
    "robot",
    "rock",
    "rocket",
    "role",
    "roll",
    "romantic",
    "roof",
    "room",
    "root",
    "rope",
    "rose",
    "rough",
    "round",
    "route",
    "royal",
    "rubber",
    "rude",
    "rule",
    "run",
    "rural",
    "rush",
    "sacred",
    "sad",
    "safe",
    "sail",
    "salad",
    "salary",
    "sale",
    "salt",
    "same",
    "sample",
    "sand",
    "satellite",
    "save",
    "scale",
    "scan",
    "scared",
    "scene",
    "school",
    "science",
    "score",
    "screen",
    "script",
    "sea",
    "search",
    "season",
    "seat",
    "second",
    "secret",
    "section",
    "secure",
    "seed",
    "seek",
    "select",
    "sell",
    "senior",
    "sense",
    "sentence",
    "series",
    "serve",
    "service",
    "session",
    "set",
    "settle",
    "seven",
    "shade",
    "shadow",
    "shake",
    "shame",
    "shape",
    "share",
    "sharp",
    "she",
    "sheet",
    "shelf",
    "shell",
    "shelter",
    "shift",
    "shine",
    "ship",
    "shirt",
    "shock",
    "shoe",
    "shoot",
    "shop",
    "shore",
    "short",
    "shot",
    "should",
    "shout",
    "show",
    "shrink",
    "shut",
    "side",
    "sign",
    "signal",
    "silent",
    "silk",
    "silly",
    "silver",
    "simple",
    "since",
    "sing",
    "single",
    "sister",
    "site",
    "size",
    "skill",
    "skin",
    "skirt",
    "sky",
    "slave",
    "sleep",
    "slice",
    "slide",
    "slight",
    "slip",
    "small",
    "smart",
    "smell",
    "smile",
    "smoke",
    "smooth",
    "snake",
    "snow",
    "social",
    "society",
    "sock",
    "soft",
    "soil",
    "solar",
    "soldier",
    "solid",
    "solve",
    "some",
    "song",
    "soon",
    "sort",
    "soul",
    "sound",
    "soup",
    "source",
    "south",
    "space",
    "spare",
    "spark",
    "speak",
    "special",
    "speed",
    "spell",
    "spend",
    "sphere",
    "spice",
    "spider",
    "spirit",
    "split",
    "sponsor",
    "sport",
    "spot",
    "spread",
    "spring",
    "square",
    "stable",
    "staff",
    "stage",
    "stair",
    "stamp",
    "stand",
    "star",
    "start",
    "state",
    "status",
    "stay",
    "steal",
    "steam",
    "steel",
    "steep",
    "stem",
    "step",
    "stick",
    "still",
    "stock",
    "stomach",
    "stone",
    "stop",
    "storage",
    "storm",
    "story",
    "straight",
    "strange",
    "stream",
    "street",
    "stress",
    "strike",
    "string",
    "strip",
    "stroke",
    "strong",
    "student",
    "studio",
    "study",
    "stuff",
    "stupid",
    "style",
    "subject",
    "success",
    "sudden",
    "sugar",
    "summer",
    "sun",
    "super",
    "supply",
    "support",
    "surface",
    "surgery",
    "surprise",
    "surround",
    "survey",
    "suspect",
    "sweet",
    "swim",
    "switch",
    "symbol",
    "system",
    "table",
    "tail",
    "take",
    "talent",
    "talk",
    "tank",
    "tape",
    "target",
    "task",
    "taste",
    "tax",
    "teach",
    "team",
    "tear",
    "tech",
    "teen",
    "tell",
    "ten",
    "tend",
    "tent",
    "term",
    "test",
    "text",
    "thank",
    "theme",
    "then",
    "theory",
    "therapy",
    "thick",
    "thing",
    "think",
    "third",
    "thirst",
    "thirty",
    "thought",
    "threat",
    "throat",
    "ticket",
    "tide",
    "tie",
    "tight",
    "tile",
    "timber",
    "time",
    "tiny",
    "tip",
    "tissue",
    "title",
    "tobacco",
    "today",
    "together",
    "token",
    "tomorrow",
    "tone",
    "tongue",
    "tonight",
    "tool",
    "tooth",
    "top",
    "topic",
    "total",
    "touch",
    "tough",
    "tour",
    "toward",
    "town",
    "track",
    "trade",
    "trail",
    "train",
    "transfer",
    "travel",
    "tree",
    "trend",
    "trial",
    "tribe",
    "trick",
    "trip",
    "tropical",
    "trust",
    "truth",
    "tube",
    "tune",
    "tunnel",
    "turn",
    "twelve",
    "twenty",
    "twice",
    "twin",
    "twist",
    "type",
    "ugly",
    "umbrella",
    "uncle",
    "under",
    "union",
    "unique",
    "unit",
    "universe",
    "university",
    "unless",
    "until",
    "update",
    "upon",
    "upper",
    "upset",
    "urban",
    "urge",
    "use",
    "useful",
    "usual",
    "vacation",
    "valley",
    "value",
    "van",
    "variety",
    "vast",
    "venture",
    "verse",
    "version",
    "veteran",
    "victory",
    "video",
    "view",
    "village",
    "violence",
    "virtual",
    "virus",
    "visible",
    "vision",
    "visit",
    "voice",
    "volume",
    "vote",
    "wage",
    "wait",
    "walk",
    "wall",
    "want",
    "war",
    "warm",
    "warn",
    "warrior",
    "wash",
    "waste",
    "watch",
    "water",
    "wave",
    "way",
    "weak",
    "wealth",
    "weapon",
    "wear",
    "weather",
    "web",
    "wedding",
    "week",
    "weight",
    "weird",
    "welcome",
    "west",
    "western",
    "wet",
    "whale",
    "wheat",
    "wheel",
    "where",
    "which",
    "while",
    "white",
    "whole",
    "whom",
    "wide",
    "wife",
    "wildlife",
    "will",
    "win",
    "wind",
    "window",
    "wine",
    "wing",
    "winter",
    "wire",
    "wise",
    "wish",
    "withdraw",
    "witness",
    "wolf",
    "woman",
    "wonder",
    "wood",
    "wool",
    "word",
    "worker",
    "world",
    "worm",
    "worry",
    "worship",
    "wound",
    "wrap",
    "wrist",
    "writer",
    "wrong",
    "yard",
    "year",
    "yellow",
    "yesterday",
    "yet",
    "yield",
    "young",
    "youth",
    "zebra",
    "zero",
    "zone",
    "zoo",
]


# ---------- Utility functions (module level) ----------
def _pick(pool: str, k: int = 1) -> str:
    """Cryptographically secure random selection of k characters from a string."""
    return "".join(secrets.choice(pool) for _ in range(k))


def _shuffle(lst: list) -> None:
    """In-place Fisher-Yates shuffle using secrets for randomness."""
    for i in range(len(lst) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        lst[i], lst[j] = lst[j], lst[i]


def _build_pool(
    lower: bool, upper: bool, digits: bool, symbols: bool, no_ambiguous: bool = False
) -> str:
    """Build a character pool from the given character categories."""
    pool = ""
    if lower:
        pool += LOWERCASE
    if upper:
        pool += UPPERCASE
    if digits:
        pool += DIGITS
    if symbols:
        pool += SYMBOLS
    if no_ambiguous:
        pool = "".join(c for c in pool if c not in AMBIGUOUS)
    if not pool:
        raise ValueError("At least one character set must be selected.")
    return pool


# ---------- Core password generation classes ----------
class Random:
    """
    Generate completely random passwords with fine-grained control
    over character sets and minimum counts.
    """

    @staticmethod
    def generate(
        length: int = 16,
        lower: bool = True,
        upper: bool = True,
        digits: bool = True,
        symbols: bool = False,
        no_ambiguous: bool = False,
        min_lower: int = 0,
        min_upper: int = 0,
        min_digits: int = 0,
        min_symbols: int = 0,
    ) -> str:
        """Create a random password meeting the given constraints."""
        pool = _build_pool(lower, upper, digits, symbols, no_ambiguous)

        required = []
        if lower:
            required.extend([LOWERCASE] * min_lower)
        if upper:
            required.extend([UPPERCASE] * min_upper)
        if digits:
            required.extend([DIGITS] * min_digits)
        if symbols:
            required.extend([SYMBOLS] * min_symbols)

        total_required = len(required)
        if total_required > length:
            raise ValueError(
                f"Sum of minimums ({total_required}) exceeds total length ({length})."
            )

        chars = [secrets.choice(req_pool) for req_pool in required]
        chars.extend(_pick(pool, length - total_required))
        _shuffle(chars)
        return "".join(chars)


class Passphrase:
    """
    Generate memorable passphrases by combining random words from a dictionary.
    """

    @staticmethod
    def generate(
        word_count: int = 4,
        separator: str = "-",
        capitalize: bool = False,
        include_number: bool = False,
    ) -> str:
        """Build a passphrase from randomly chosen words."""
        if word_count < 1:
            raise ValueError("Word count must be at least 1.")
        words = [secrets.choice(WORDS) for _ in range(word_count)]
        if capitalize:
            words = [w.capitalize() for w in words]
        phrase = separator.join(words)
        if include_number:
            phrase += separator + str(secrets.randbelow(10))
        return phrase


class Pronounceable:
    """
    Generate passwords that alternate vowels and consonants for easy pronunciation.
    """

    VOWELS = "aeiou"
    CONSONANTS = "bcdfghjklmnpqrstvwxyz"

    @staticmethod
    def generate(length: int = 10) -> str:
        """Create a pronounceable password of the given length."""
        password = []
        start_vowel = secrets.choice([True, False])
        for i in range(length):
            if (i % 2 == 0 and start_vowel) or (i % 2 != 0 and not start_vowel):
                password.append(secrets.choice(Pronounceable.VOWELS))
            else:
                password.append(secrets.choice(Pronounceable.CONSONANTS))
        return "".join(password)


class Pattern:
    """
    Generate passwords based on a pattern string.
    Pattern letters: l/L (lowercase), u/U (uppercase), d/D (digit), s/S (symbol).
    Any other character is kept verbatim.
    """

    @staticmethod
    def generate(template: str, custom_symbols: Optional[str] = None) -> str:
        """Build a password following the provided template."""
        sym = custom_symbols if custom_symbols is not None else SYMBOLS
        char_map = {
            "l": LOWERCASE,
            "L": LOWERCASE,
            "u": UPPERCASE,
            "U": UPPERCASE,
            "d": DIGITS,
            "D": DIGITS,
            "s": sym,
            "S": sym,
        }
        result = []
        for ch in template:
            if ch in char_map:
                result.append(secrets.choice(char_map[ch]))
            else:
                result.append(ch)
        return "".join(result)


class Evaluator:
    """
    Estimate the strength of a given password and provide user-friendly feedback.
    """

    @staticmethod
    def evaluate(password: str) -> Tuple[str, str]:
        """Return (strength_level, explanation)."""
        length = len(password)
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in SYMBOLS for c in password)

        charset_size = 0
        if has_lower:
            charset_size += 26
        if has_upper:
            charset_size += 26
        if has_digit:
            charset_size += 10
        if has_symbol:
            charset_size += len(SYMBOLS)
        entropy = length * math.log2(charset_size) if charset_size > 0 else 0

        if length < 8:
            return "Weak", "Password too short. Use at least 12 characters."
        if entropy < 40:
            return "Fair", "Mix uppercase, lowercase, digits, and symbols."
        if entropy < 60:
            return "Good", "Decent strength; longer is better."
        if entropy < 80:
            return "Strong", "Suitable for sensitive accounts."
        return "Very Strong", "Excellent resistance against attacks."


# ---------- Helper functions for output ----------
def _clipboard(text: str) -> None:
    """Copy text to the system clipboard if pyperclip is available."""
    try:
        import pyperclip

        pyperclip.copy(text)
        print("✅ Password copied to clipboard.")
    except ImportError:
        print("⚠️ Install pyperclip for automatic clipboard copy.")


def _save(passwords: list, filename: str = "passwords.txt") -> None:
    """Append a list of passwords to a file."""
    try:
        with open(filename, "a", encoding="utf-8") as f:
            for pw in passwords:
                f.write(pw + "\n")
        print(f"✅ {len(passwords)} password(s) saved to '{filename}'.")
    except Exception as e:
        print(f"❌ Failed to save: {e}")


# ---------- Application entry point (questionary-based menu + CLI) ----------
class App:
    """Main application with a questionary-powered interactive menu or CLI."""

    def run(self):
        """Parse CLI arguments or launch the interactive menu."""
        parser = argparse.ArgumentParser(description="Password Generator Pro (OOP)")
        sub = parser.add_subparsers(dest="command", help="Subcommand")

        # 'random' subcommand
        rand = sub.add_parser("random", help="Generate random passwords")
        rand.add_argument("-l", "--length", type=int, default=16)
        rand.add_argument("--lower", action="store_true", default=True)
        rand.add_argument("--upper", action="store_true", default=True)
        rand.add_argument("--digits", action="store_true", default=True)
        rand.add_argument("--symbols", action="store_true", default=False)
        rand.add_argument("--no-ambiguous", action="store_true")
        rand.add_argument("--min-lower", type=int, default=0)
        rand.add_argument("--min-upper", type=int, default=0)
        rand.add_argument("--min-digits", type=int, default=0)
        rand.add_argument("--min-symbols", type=int, default=0)
        rand.add_argument("-c", "--count", type=int, default=1)
        rand.add_argument("--copy", action="store_true")
        rand.add_argument("--save", type=str)

        # 'passphrase' subcommand
        phrase = sub.add_parser("passphrase", help="Generate passphrases")
        phrase.add_argument("-n", "--words", type=int, default=4)
        phrase.add_argument("-s", "--separator", default="-")
        phrase.add_argument("--capitalize", action="store_true")
        phrase.add_argument("--number", action="store_true")
        phrase.add_argument("-c", "--count", type=int, default=1)
        phrase.add_argument("--copy", action="store_true")
        phrase.add_argument("--save", type=str)

        # 'pronounce' subcommand
        pron = sub.add_parser("pronounce", help="Generate pronounceable passwords")
        pron.add_argument("-l", "--length", type=int, default=10)
        pron.add_argument("-c", "--count", type=int, default=1)
        pron.add_argument("--copy", action="store_true")

        # 'pattern' subcommand
        pat = sub.add_parser("pattern", help="Generate from a pattern (e.g., LLLDDDSS)")
        pat.add_argument("template", help="Pattern string")
        pat.add_argument("--symbols", help="Custom symbol set")
        pat.add_argument("-c", "--count", type=int, default=1)
        pat.add_argument("--copy", action="store_true")

        # 'strength' subcommand
        strength = sub.add_parser("strength", help="Evaluate password strength")
        strength.add_argument("password", help="Password to check")

        args = parser.parse_args()

        if args.command == "random":
            pws = []
            for _ in range(args.count):
                pw = Random.generate(
                    length=args.length,
                    lower=args.lower,
                    upper=args.upper,
                    digits=args.digits,
                    symbols=args.symbols,
                    no_ambiguous=args.no_ambiguous,
                    min_lower=args.min_lower,
                    min_upper=args.min_upper,
                    min_digits=args.min_digits,
                    min_symbols=args.min_symbols,
                )
                pws.append(pw)
                print(pw)
            if args.copy:
                _clipboard(pws[-1])
            if args.save:
                _save(pws, args.save)

        elif args.command == "passphrase":
            pws = []
            for _ in range(args.count):
                pw = Passphrase.generate(
                    word_count=args.words,
                    separator=args.separator,
                    capitalize=args.capitalize,
                    include_number=args.number,
                )
                pws.append(pw)
                print(pw)
            if args.copy:
                _clipboard(pws[-1])
            if args.save:
                _save(pws, args.save)

        elif args.command == "pronounce":
            pws = []
            for _ in range(args.count):
                pw = Pronounceable.generate(length=args.length)
                pws.append(pw)
                print(pw)
            if args.copy:
                _clipboard(pws[-1])

        elif args.command == "pattern":
            pws = []
            for _ in range(args.count):
                pw = Pattern.generate(
                    template=args.template, custom_symbols=args.symbols
                )
                pws.append(pw)
                print(pw)
            if args.copy:
                _clipboard(pws[-1])

        elif args.command == "strength":
            level, advice = Evaluator.evaluate(args.password)
            print(f"Strength: {level}\n{advice}")

        else:
            self._menu()

    # ---------- Interactive menu using Questionary ----------
    def _menu(self):
        """Interactive menu loop powered by questionary."""
        while True:
            choice = questionary.select(
                "🔐 What would you like to do?",
                choices=[
                    "1. Random password",
                    "2. Passphrase (words)",
                    "3. Pronounceable password",
                    "4. Pattern-based password",
                    "5. Evaluate password strength",
                    "6. Exit",
                ],
            ).ask()

            if choice is None or choice == "6. Exit":
                print("Goodbye!")
                break

            try:
                if choice == "1. Random password":
                    self._menu_random()
                elif choice == "2. Passphrase (words)":
                    self._menu_passphrase()
                elif choice == "3. Pronounceable password":
                    self._menu_pronounceable()
                elif choice == "4. Pattern-based password":
                    self._menu_pattern()
                elif choice == "5. Evaluate password strength":
                    pw = questionary.text("Enter the password to evaluate:").ask()
                    if pw:
                        level, advice = Evaluator.evaluate(pw)
                        print(f"Strength: {level}\n{advice}")
            except Exception as e:
                print(f"Error: {e}")

    def _menu_random(self):
        """Sub-menu for random password generation."""
        length = int(questionary.text("Password length:", default="16").ask())
        charsets = questionary.checkbox(
            "Select character sets:",
            choices=[
                questionary.Choice("lowercase", checked=True),
                questionary.Choice("uppercase", checked=True),
                questionary.Choice("digits", checked=True),
                questionary.Choice("symbols"),
            ],
        ).ask()
        lower = "lowercase" in charsets
        upper = "uppercase" in charsets
        dig = "digits" in charsets
        sym = "symbols" in charsets

        noamb = questionary.confirm(
            "Exclude ambiguous characters (e.g., I, l, 1, O, 0)?", default=False
        ).ask()

        # Minimums
        min_l = int(
            questionary.text("Minimum lowercase characters:", default="0").ask()
        )
        min_u = int(
            questionary.text("Minimum uppercase characters:", default="0").ask()
        )
        min_d = int(questionary.text("Minimum digits:", default="0").ask())
        min_s = int(questionary.text("Minimum symbols:", default="0").ask())

        count = int(questionary.text("How many passwords?", default="1").ask())

        pws = []
        for _ in range(count):
            pw = Random.generate(
                length, lower, upper, dig, sym, noamb, min_l, min_u, min_d, min_s
            )
            pws.append(pw)
            print(f"🔑 {pw}")

        if questionary.confirm(
            "Copy the last password to clipboard?", default=False
        ).ask():
            _clipboard(pws[-1])
        if questionary.confirm("Save passwords to a file?", default=False).ask():
            fname = questionary.text("Filename:", default="passwords.txt").ask()
            _save(pws, fname)

    def _menu_passphrase(self):
        """Sub-menu for passphrase generation."""
        num = int(questionary.text("Number of words:", default="4").ask())
        sep = questionary.text("Separator:", default="-").ask()
        cap = questionary.confirm("Capitalize each word?", default=False).ask()
        num_end = questionary.confirm("Append a digit at the end?", default=False).ask()
        count = int(questionary.text("How many passphrases?", default="1").ask())

        phrases = []
        for _ in range(count):
            ph = Passphrase.generate(num, sep, cap, num_end)
            phrases.append(ph)
            print(f"📜 {ph}")

        if questionary.confirm(
            "Copy the last passphrase to clipboard?", default=False
        ).ask():
            _clipboard(phrases[-1])

    def _menu_pronounceable(self):
        """Sub-menu for pronounceable password generation."""
        length = int(questionary.text("Length:", default="10").ask())
        count = int(questionary.text("How many?", default="1").ask())

        for _ in range(count):
            pw = Pronounceable.generate(length)
            print(f"🗣️ {pw}")

    def _menu_pattern(self):
        """Sub-menu for pattern-based password generation."""
        tmpl = questionary.text(
            "Pattern (L=lowercase, U=uppercase, D=digit, S=symbol):",
            default="LLLUUUDDDSSS",
        ).ask()
        custom_sym = questionary.text("Custom symbols (press Enter for default):").ask()
        if not custom_sym:
            custom_sym = None
        count = int(questionary.text("How many?", default="1").ask())

        for _ in range(count):
            pw = Pattern.generate(tmpl, custom_sym)
            print(f"🎯 {pw}")


if __name__ == "__main__":
    App().run()
