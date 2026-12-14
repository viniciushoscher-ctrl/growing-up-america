import sys; sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..", "pipeline"))
from scriptkit import sc, ch, save, S

# Grandma Ruth 122 · Christmas recipe: brown sugar glazed ham (searches for "ham glaze" peak on Christmas Eve)

sc("""Sweetheart, a glazed Christmas ham should be the easiest dinner of the whole year. It comes already cooked. All you have to do is warm it up and glaze it. And still, most hams I'm served at Christmas are dry and stringy on the outside, cold in the middle, with a burnt, bitter glaze sliding off the top. And it's always the same five mistakes.""",
   "glazed christmas ham on platter", "DRY AND BURNT")
sc("""So tonight I'm giving you the Christmas ham my mother made on Elm Street, step by step. And stay with me, because the last secret is a can of something cheap that every grandma had in her pantry, and it's why her ham was so juicy my father said you could drink it with a straw.""",
   "1950s pantry shelf with cans", "A CHEAP CAN")

ch("The Christmas ham")
sc("""In the old days, honey, the Christmas ham was the hog that was killed in the fall, salted, and hung in the smokehouse until December. By Christmas it was perfectly cured. My grandmother on the farm in Ohio still did it that way. By the time I was a girl in the fifties, we bought our ham from Mr. Becker, the butcher on Main Street, and my mother ordered it the first week of December.""",
   "old farm smokehouse hams hanging", "THE SMOKEHOUSE")
sc("""Mr. Becker wrapped it in brown paper and tied it with string, and my father carried it home on the bus on his lap like a baby. That ham fed eleven people on Christmas Day, honey, and then it fed us for a week after. Sandwiches, ham and eggs, and the bone went into the soup pot on New Year's. In a minute I'll tell you how to pick the right ham, because that's where most people go wrong.""",
   "butcher shop 1950s wrapping meat in paper", "MR. BECKER'S HAM")

ch("Picking the ham")
sc("""Mistake number one is buying the wrong ham. Look for a fully cooked, bone-in ham, the shank end or the butt end, about eight to ten pounds. The bone gives you flavor and keeps the meat juicy. A spiral sliced ham is easy to serve, honey, but it dries out twice as fast, because all those cuts let the juice run out. If you buy spiral, you have to be extra careful with the next mistake.""",
   "bone-in ham on cutting board", "BONE-IN IS BETTER")
sc("""And here's what you need for the glaze. One cup of packed brown sugar. Two tablespoons of Dijon or yellow mustard. Two tablespoons of honey. A quarter teaspoon of ground cloves. And whole cloves to stud the top, if you want it to look like the pictures in the magazines. My mother always did. She said a ham without cloves looked naked.""",
   "brown sugar mustard honey cloves", "A HAM WITHOUT CLOVES")

ch("Heating mistakes")
sc("""Mistake number two is a hot oven. People put the ham in at four hundred degrees to hurry it up. The outside dries out and the middle is still cold. Your ham is already cooked, honey. You're only warming it. Three hundred twenty-five degrees, low and slow, about fifteen minutes a pound. For a ten pound ham, that's about two and a half hours.""",
   "oven thermostat dial set low", "325, LOW AND SLOW")
sc("""If Grandma's recipe is helping you, tap the like button for me, sweetheart. It helps more people find these videos. Mistake number three is a dry pan. Put the ham cut side down in a roasting pan, pour about a cup of water or apple juice into the bottom, and cover the whole thing tight with foil. That makes steam, and the steam keeps the ham juicy the whole time it warms. Later I'll tell you what my mother poured in instead.""",
   "ham in roasting pan covered with foil", "COVER IT TIGHT")
sc("""Before it goes in, score the fat. Take a sharp knife and cut lines about a half inch deep, one inch apart, one way and then the other, so you get little diamonds all over. Press a whole clove into the middle of every diamond. The cuts let the glaze sink into the meat instead of sliding off. My job was handing my mother the cloves, one at a time, and I took it very seriously.""",
   "scoring ham fat in diamond pattern", "DIAMONDS AND CLOVES")

ch("Glazing mistakes")
sc("""Mistake number four is glazing too early. Almost everybody does it. They brush the glaze on at the beginning, and after two hours the sugar burns black and bitter. The glaze goes on only in the last thirty minutes. Take the foil off, turn the oven up to four hundred, brush on a third of the glaze, and put it back in. Every ten minutes, brush on more. Three coats.""",
   "brushing glaze on baked ham", "ONLY AT THE END")
sc("""So far, buy bone-in, low oven, cover it tight, and glaze only at the end. Now mistake number five. Cutting it right away. Let the ham rest on the counter for twenty minutes, loosely covered with foil, before you slice it. If you cut it hot out of the oven, all the juice runs onto the cutting board. Twenty minutes is just enough time to make the gravy and get everybody to the table.""",
   "ham resting on carving board", "LET IT REST")
sc("""To check that it's warmed through, use a meat thermometer in the thickest part, not touching the bone. You want one hundred forty degrees. My mother didn't have a thermometer, honey. She stuck a long fork in the middle and then touched the fork to her lip. If it was warm, the ham was ready. Don't do that. Buy the thermometer. But I'll tell you, she was never wrong.""",
   "meat thermometer in roast ham", "140 DEGREES")

sc("""If you bought a spiral sliced ham, honey, here's how to save it. Wrap it completely in foil, cut side down, with the pineapple juice inside the foil, and take ten minutes a pound instead of fifteen. Glaze it only in the last fifteen minutes, and spoon the glaze between the slices. Spiral hams already come warm all the way through much faster, so don't let them sit in the oven one minute longer.""",
   "spiral sliced ham wrapped in foil", "SAVING A SPIRAL HAM")
sc("""And if your ham is too salty, which happens with country hams and some cheaper ones, do what my grandmother did on the farm. Soak it in a big pot of cold water in the icebox overnight, and change the water once. It pulls out a lot of the salt. Then dry it off and bake it the same way. Taste a little slice off the end first, and you'll know.""",
   "ham soaking in large pot of water", "TOO SALTY?")

ch("The secret")
sc("""Now here's my mother's secret, sweetheart. Remember the cup of water in the bottom of the pan? She didn't use water. She used a can of pineapple juice. The cheap kind, a dime a can at the A and P. The pineapple steams up into the ham for two hours and keeps it juicy and sweet. And the acid in it makes the meat tender. That's why my father said you could drink it with a straw.""",
   "vintage can of pineapple juice", "PINEAPPLE JUICE")
sc("""And for the glaze, she stirred three tablespoons of that same pineapple juice from the bottom of the pan into her brown sugar and mustard. It turns the glaze shiny, like glass, and it tastes like the ham. Then she put pineapple rings on top with toothpicks and a maraschino cherry in the middle of every ring. It was the fanciest thing we ever had, honey. We thought we were the Rockefellers.""",
   "ham with pineapple rings and cherries", "LIKE THE ROCKEFELLERS")
sc("""And don't throw away the drippings in the pan. Pour them in a saucepan, skim off the fat, and simmer them for five minutes with a spoonful of brown sugar and a little more mustard. That's the sauce for the table. My father poured it on his ham, on his potatoes, on his green beans, and once, Danny swore, on his pie. My mother pretended not to see.""",
   "gravy boat with ham sauce on christmas table", "ON HIS PIE")

ch("Christmas dinner")
sc("""We always had it with scalloped potatoes, green beans, my mother's dinner rolls, and a relish tray with olives and celery and pickled beets. Eleven people around a table meant for six. The little kids at a card table in the living room, by the tree. I sat at the card table until I was sixteen, honey, and I didn't mind one bit, because the card table was right next to the cookie plate.""",
   "1950s family christmas dinner table", "THE CARD TABLE")
sc("""The first Christmas Harold and I hosted, in nineteen sixty-six, I was so nervous I called my mother three times that morning. The third time, she said, Ruthie, did you open the pineapple juice? I said yes, Mama. She said, then stop calling me and put on your lipstick. That ham came out perfect. Harold carved it at the head of the table, like my father did. I still have that carving knife.""",
   "young couple carving ham 1960s", "PUT ON YOUR LIPSTICK")

ch("The leftovers")
sc("""And save that bone, sweetheart. Wrap it and freeze it. On New Year's Day, it goes in a pot with black-eyed peas, and that's good luck for the whole year. I'll show you how my mother made those in another video. The leftover ham keeps four days in the refrigerator, or two months in the freezer, sliced and wrapped in wax paper and foil.""",
   "ham bone and dried beans in pot", "SAVE THE BONE")
sc("""Make it this Christmas, honey, and use the pineapple juice. Tell me in the comments, what does your family eat for Christmas dinner, ham or turkey? There are more of my Christmas recipes in the playlist right there on your screen. Merry Christmas, sweetheart. Good night.""",
   "christmas ham dinner by the tree", "MERRY CHRISTMAS")

for s in S:
    s["cuts"], s["moves"] = 2, True

save("grandma122", "Christmas Ham EVERYONE's Grandma Made (Why Yours Comes Out DRY)",
     ["Grandma Ruth is a narrated character built from real memories and records of the era.",
      "Curing and smoking hogs slaughtered in late fall for Christmas was a common rural American tradition before refrigeration.",
      "USDA: reheat fully cooked, vacuum-packed hams to 140F at 325F (about 15-18 min per pound for whole bone-in hams).",
      "Recipe as written by Grandma Ruth: 8-10 lb fully cooked bone-in ham, cut side down, 1 can pineapple juice in the pan, covered, 325F ~15 min/lb; glaze of 1 cup brown sugar, 2 tbsp mustard, 2 tbsp honey, 1/4 tsp cloves, 3 tbsp pan juice, brushed on in 3 coats in the last 30 min at 400F; rest 20 min."],
     "christmas recipe", minutes=(9, 14.5), voice="en_US-lessac-high")
