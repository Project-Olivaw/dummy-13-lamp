"""What this manual is about. Everything project-specific that the shared tools need lives here."""
NAME = "Dummy 13 Lamp"
SUBTITLE = "A poseable printed figure that holds a GU10 LED spotlight, wired by a beginner with a meter in hand"
SUMMARY = ("A desk lamp made of a Dummy 13 figure at 250 %, a GU10 spotlight head, a printed box for the two joints at the lamp, and a printed box in the cord for a red rocker switch. "
           "Written for a maker who prints well and has never wired anything to the wall. "
           "57 printed pieces from the plates used here, 5 of ours (two boxes with lids and a left hand), and one laptop power cord with its end cut off. "
           "One lamp has been built and lights, with the bought lamp cord; the laptop cord and rocker box have not been built. Its meter readings, its temperature after an hour and its long-term behaviour are not recorded yet. Every picture is a drawing, not a photograph. "
           "Eight optional armour kits and nine accessories for its hands change its look: they are designed, and none has been printed yet.")
AUTHOR = "Juan Manuel Young Hoyos"
HANDLE = "@Youngermaster"
VERSION = "0.1"
PLACE_DATE = "Medellín, December 2026"
REPO = "https://github.com/Project-Olivaw/dummy-13-lamp"
KEYWORDS = "Dummy 13, GU10, LED, desk lamp, 3D printing, PETG, mains wiring, soldering, heat shrink, rocker switch, beginner, Colombia, RETIE"
PDF = "dummy-13-lamp-build-guide.pdf"
STEP = "hardware/cad/joint-box.step"          # our own part; the figure and lamp parts are other people's (LICENSES.md)

# (label, link, what is there): cover, About page, top of the Markdown manual
LINKS = [
    ("The lamp", "https://www.printables.com/model/1147982-dummy-13-gu10-lamp-remix", "Dummy 13 GU10 Lamp Remix by SpaceKaseJase, CC BY-NC-SA 4.0: the head, ring and neck socket"),
    ("The figure", "https://www.printables.com/model/981111-dummy-13-version-10", "Dummy 13 Version 1.0 by Gabriel Rosiak (soozafone), CC BY 4.0: the figure and its official assembly guide"),
    ("Project Olivaw", "https://github.com/Project-Olivaw", "Everything else in Project Olivaw"),
]
FACTS = [("Printed", "figure at 250 %, lamp head, our joint box and our switch box (2 pieces each)"),
         ("Light", "one 7 W GU10 LED at 120 V, 60 Hz: about 0.06 A"),
         ("Status", "One lamp lit, second route, not measured. Kits not printed")]

CONTENT_MODULES = ["content_a", "content_b", "content_c", "content_d", "content_e"]
SHOT_MODULES = []                             # the pictures come from ../pictures.sh, not from the kit's renderer
COLORS = []


def extra_parts(parts):
    return {}
