import sys; sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..", "pipeline"))
from scriptkit import sc, ch, save, S

# Grandma Ruth 125 · Everyday recipe: New Year's black-eyed peas (searches spike Dec 30 to Jan 1 every year)

sc("""Sweetheart, on New Year's Day, millions of American families eat a bowl of black-eyed peas for good luck. And most of those bowls are bland, gray and mushy, with peas split open and falling apart, and no flavor at all except salt. No wonder people eat one spoonful for luck and push the rest away. And it's always the same five mistakes.""",
   "bowl of black-eyed peas new year", "BLAND AND MUSHY")
sc("""So tonight I'm giving you the New Year's black-eyed peas my mother made on Elm Street, step by step. And stay with me, because the last secret is a little splash of something she added right at the end, and it's why people who said they hated black-eyed peas went back for a second bowl.""",
   "pot of beans simmering on stove", "A LITTLE SPLASH")

ch("Why we eat them")
sc("""The tradition comes from the South, honey, and it's very old. Black-eyed peas came to America with enslaved West Africans, and they became a food of the Southern poor, black and white. The story goes that during the Civil War, the armies took everything from the farms, but left the peas, because they thought they were only animal feed. And those peas kept whole families alive through the winter.""",
   "southern farm field 19th century photograph", "THEY LEFT THE PEAS")
sc("""So the peas came to mean luck, and the luck got bigger every year. Eat them on New Year's Day, and you'll have luck all year. Serve them with greens, collards or cabbage, which look like folded dollar bills, and you'll have money. And cornbread, which looks like gold. My mother was from Ohio, honey, not the South. In a minute I'll tell you how a Yankee grandmother ended up making them every year.""",
   "black-eyed peas collard greens and cornbread", "PEAS, GREENS AND GOLD")
sc("""In nineteen fifty-one, a family from Tennessee moved in across the street from us on Elm Street. The Pruitts. Mr. Pruitt worked at the plant with my father. And on New Year's Day, Mrs. Pruitt brought over a pot of black-eyed peas and a pan of cornbread, and told my mother that if we didn't eat them, she couldn't be responsible for what happened to us that year. My mother ate two bowls.""",
   "neighbor bringing food dish 1950s", "THE PRUITTS")

ch("What you need")
sc("""Here's what you need. One pound of dried black-eyed peas. A smoked ham hock, or the ham bone you saved from Christmas dinner, or four slices of thick bacon. One onion, one green bell pepper, two ribs of celery, all chopped. Three cloves of garlic. A bay leaf. A half teaspoon of red pepper flakes. Six cups of chicken broth or water. Salt and black pepper.""",
   "dried black-eyed peas and ham hock", "SAVE THE HAM BONE")
sc("""And one more thing. A little bottle of hot pepper vinegar, or plain apple cider vinegar. Don't forget it, honey. That's the splash. Mrs. Pruitt brought her own little bottle with peppers floating in it, and set it on our table like it was the guest of honor. In the South, every table had one. Later I'll tell you exactly how to use it.""",
   "bottle of pepper vinegar on table", "THE GUEST OF HONOR")

ch("Bean mistakes")
sc("""Mistake number one is using canned peas for the whole thing. They're already cooked soft, so by the time they take on any flavor, they're mush. Dried peas are cheaper and they hold their shape. Rinse them in a colander and pick through them for little stones and shriveled ones. My mother spread them on a dish towel, and that was my job. I found a stone every year, honey. Every single year.""",
   "sorting dried beans on dish towel", "PICK OUT THE STONES")
sc("""If Grandma's recipe is helping you, tap the like button for me, sweetheart. It helps more people find these videos. Here's the good news about black-eyed peas. Unlike most dried beans, you don't have to soak them overnight. They're small and tender. If you want, soak them in cold water for an hour while you chop, and they'll cook a little more evenly. But skipping the soak is fine, honey.""",
   "dried peas soaking in bowl of water", "NO OVERNIGHT SOAK")
sc("""Mistake number two is no flavor base. People dump the peas in water with salt and boil them. That's where the gray, bland taste comes from. In your pot, cook the bacon, or warm a little oil if you're using a ham hock, then cook the onion, pepper and celery for eight minutes until soft and sweet. Then the garlic and red pepper flakes for one minute. That's where the flavor starts.""",
   "onion celery pepper cooking in pot", "BUILD THE FLAVOR")

ch("Cooking mistakes")
sc("""Now add the peas, the ham hock or ham bone, the bay leaf and the broth. Mistake number three is boiling them hard. A hard boil cracks the skins and the peas burst into mush. Bring it just to a boil, then turn it right down to a gentle simmer, with the lid tilted a little. Forty-five minutes to an hour, until they're tender but still whole.""",
   "black-eyed peas simmering gently", "A GENTLE SIMMER")
sc("""Mistake number four is salting too early. If you salt the peas at the start, with salty ham in the pot, you can't take it back, and by the end it's too salty. The ham gives off salt as it cooks. Taste it only after the peas are tender, and add salt then. Pull the meat off the ham hock, chop it, and put it back in the pot. Throw away the bone and the bay leaf.""",
   "pulling meat from ham hock", "SALT AT THE END")
sc("""So far, use dried peas, build the flavor first, a gentle simmer, and salt only at the end. Now, if your peas are too soupy, mash a big spoonful against the side of the pot and stir it in. That thickens it naturally. And now mistake number five, the one Mrs. Pruitt taught my mother. Stay with me, because this is the secret.""",
   "mashing beans against side of pot", "TOO SOUPY?")

ch("The secret")
sc("""Mistake number five is forgetting the acid, honey. Beans and ham are rich and heavy, and without something sharp, they taste flat and muddy, no matter how much salt you use. Right before serving, stir in one tablespoon of hot pepper vinegar or apple cider vinegar. One tablespoon. It wakes the whole pot up. It tastes brighter and meatier at the same time, and nobody can tell there's vinegar in it.""",
   "spoon of vinegar over pot of beans", "WAKE IT UP")
sc("""Mrs. Pruitt taught my mother one more thing. Put a shiny dime in the pot before you serve it. Whoever finds the dime in their bowl gets the most luck of the whole year. Wash it well, honey, and tell everyone before they eat, so nobody swallows it. My father found the dime in nineteen fifty-four, and that spring he got his promotion to foreman. Nobody in our house ever doubted the peas again.""",
   "silver dime on wooden table", "THE LUCKY DIME")

sc("""If you're short on time, sweetheart, here's the quick way for a busy New Year's morning. Use two cans of black-eyed peas, rinsed, but build the same flavor base first with the bacon, onion, pepper and celery, and add chopped leftover ham. Then simmer only fifteen minutes, gently, so they don't fall apart. Don't forget the vinegar. It's not quite my mother's, honey, but the luck counts the same.""",
   "canned black-eyed peas rinsed in colander", "THE QUICK WAY")
sc("""They keep five days in the refrigerator, and they freeze beautifully for three months. And they get better every day, honey, because the peas soak up the ham. My mother always made a double pot and froze half. In February, when the money was thin and the snow was deep, she'd pull out that container and say, look here, a little more luck. And she always found the dime again, somehow.""",
   "containers of soup in freezer", "A LITTLE MORE LUCK")

ch("New Year's Day")
sc("""Serve it in bowls over a spoonful of white rice, with the vinegar bottle on the table, a pan of cornbread, and a pot of greens or cabbage. In the South, peas over rice is called Hoppin' John, and the leftovers the next day, with more greens mixed in, are Skippin' Jenny. That's how you stretch your luck, honey, the Pruitts used to say.""",
   "hoppin john with rice and cornbread", "HOPPIN' JOHN")
sc("""Harold never believed in luck. Every New Year's he'd say, Ruthie, it's just beans. And every New Year's, he ate a bowl anyway, just in case. In nineteen seventy-nine, he got the dime. And that year he won a turkey at the church raffle. A turkey, honey. He talked about that turkey for twenty years. He never said it was just beans again.""",
   "1970s church raffle prize turkey", "JUST IN CASE")

ch("Grandma's kitchen")
sc("""Make them for New Year's, sweetheart, and don't forget the vinegar and the dime. Tell me in the comments, what does your family eat on New Year's Day for luck? There are more of my everyday recipes in the playlist right there on your screen. Happy New Year, honey. Good night.""",
   "new year's day family dinner table", "HAPPY NEW YEAR")

for s in S:
    s["cuts"], s["moves"] = 4, True

save("grandma125", "New Year's Black-Eyed Peas EVERYONE Makes WRONG (Why They're BLAND)",
     ["Grandma Ruth is a narrated character built from real memories and records of the era.",
      "Black-eyed peas came to the Americas from West Africa through the slave trade; eating them on New Year's Day for luck is a Southern US tradition. The Civil War story (Union troops leaving the peas as animal feed) is a popular legend, told here as such.",
      "Hoppin' John (peas and rice) is a Lowcountry dish; 'Skippin' Jenny' is the name for its leftovers.",
      "Recipe as written by Grandma Ruth: 1 lb dried black-eyed peas, ham hock or ham bone, onion, green pepper, celery, garlic, bay leaf, 1/2 tsp red pepper flakes, 6 cups broth; gentle simmer 45-60 min, salt at the end, 1 tbsp pepper vinegar or cider vinegar before serving."],
     "everyday recipe", minutes=(9, 14.5), voice="en_US-lessac-high")
