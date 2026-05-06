#Kit Database

#Dictionnaires
queues = {}

#All the commands
commands = {
    "hello" : "I'll send you a message!",
    "funfact" : "I'll send you one of Flora's famous fun facts!",
    "ping" : "I'll tell you my latency",
    "choice" : "I will make a choice between all the options you give me for you ;3",
    "senddm" : "I will send you a private message :0",
    "stats" : "I'll show you all the stats I keep track of for you!\nYou can also use this command with the specific stat you want! (Ex: !stats uwu)",
    "join" : "I will connect to your VC",
    "leave" : "I will disconnect from the VC I'm in",
    #"play" : "I will play the song you tell me to or put it in a queue",
    #"pause" : "I will pause the song I'm playing",
    #"resume" : "I will continue a song I paused",
    #"skip" : "I will skip the currently playing song",
    "dice" : "I will roll a dice with the specified number of sides and then, the specified number of times. You can also add a number afterwards. (Ex: !dice 20 3 -1 to roll 3d20-1)",
    "shop" : "Enter this and you'll see the Foxhearts' shop!",
    "trans" : "With this, I can send VixxyCoins from you to a friend you mention! (Ex: !trans 100 @[your nerdy ass friend])"
}

#Number of the line for each stat in the personal user database
statsLines = {
    "uwu" : 0,
    "payday" : 1,
    "vixxycoin" : 2,
    "womp" : 3
}

statsMsg = {
    "uwu" : "Times UwU'd: ",
    "payday" : "Times fucked up in Payday: ",
    "vixxycoin" : "Number of Vixxy Coins: ",
    "womp" : "Times Womped: "
}

#Lists
cuteWords = [
    "uwu",
    "owo",
    "umu",
    "ovo",
    "murf",
    "cwinge",
    "womp"
]

cuteComs = [
    "OwO!",
    "UwU!",
    "Nobody's cuter than me. You're cute tho",
    "NOM! That's cute!",
    "Nyan!",
    "Nyaa~",
    "Kyaaaa~",
    "Okay, {0.author.mention}, that was pretty cute.",
    "Too cute! You're gonna get in trouble with the cute police, {0.author.mention}!",
    "{0.author.mention}?",
    "This is the cute police, you're being arrested {0.author.mention}.",
    "=w=",
    "Cats should clearly rule the world",
    ":3",
    ";3",
    ">:3c"
]

uwu = ["uwu"]

womp = [
    "womp",
    "w0mp"
    ]

funFacts = [
    #"Winter 2024, Flora finished her exams and still had way too much energy from adrenaline all day long",
    #"Flora has seen almost no content about the DLC for the game Outer Wilds",
    "Everyone is weak to exploding",
    "Helping new players in Monster Hunter : World gives you big rewards",
    "On her first playthrough of Elden Ring, Flora one tried Malenia... (Stop flexing mom)",
    "A well managed railroad system can have as many stops as it wants",
    #"Winter 2024, Flora made cookie dough and baked cookies one at a time over the span of a month",
    "Flora has a number of logs where she records thoughts about every book she reads, game she plays, movie she watches and the such",
    "Flora was born in France, she has double nationality",
    "Flora has three cats: Pirate, Linus and Scrank!",
    "At some point, English peeps tried to make Japanese speakers speak english. They stopped when they realized Japanese people had a bigger litteracy percentage than them",
    "Flora is studying in Computer Imaging to get a job as a writer",
    "My name used to be Felix but I'm a rebel and chose a new one!",
    "The continent of America was almost called Atlantis apparently",
    "Flora is gay",
    "You should really read \"A Practical Guide to Evil\"!",
    "Using a walkman as a boot drive does not work. It also breaks it."
]

statuses = [
    #Status will be : [one of the following]
    "Playing with my mom",
    "Playing with your feelings",
    "Playing hard to get",
    "Playing on my DS past bedtime",
    "Playing hide and seek (Don't tell mom I'm here!)",
    "Playing D&D (I'm playing a Tiefling Bard :3c)",
    "Playing with fire",
    "Playing favorites",
    "Playing you like a damn fiddle",
    "Playing hooky",
    "Playing a trick on you!",
    "Playing video games",
    "Organizing the revolution",
    "Making carbonara :3",
    "Watching Erased... Again",
    "Your tears are an aphrodisiac",
    "Nanaka best boy",
    "Waiting for Flora to finish her homework...",
    "Stab the kidney, loot the corpse",
    "Finnegan stole my RAM"
]

songRegistry = [
    "SICK_HACK",
    "RAD_GAL"
]

shopDescriptor = "# \~\~\~\~\~ FOXHEART'S \~\~\~\~\~\nWups, there's nothing available rn\n- Cock"

shopPrices = {
    "Cock" : 100
}

fishGifs = [
    "https://tenor.com/view/fish-sucking-thumb-gif-20189995",
    "https://tenor.com/view/fish-carp-bathtub-finsh-fishe-gif-12214418028289939546",
    "https://tenor.com/view/fish-binky-fish-binky-fish-with-binky-pacifier-gif-26807279"
]