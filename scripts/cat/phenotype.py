from .genotype import Genotype
from random import choice, randint, random
from scripts.cat.breed_functions import find_my_breed
from scripts.special_dates import SpecialDate, is_today
import i18n

class Phenotype(Genotype):

    def __init__(self, odds, ban_genes=True):
        super().__init__(odds, ban_genes)
        self.length = ""

        self.highwhite = ""
        self.fade = ""
        self.colour = ""
        self.silvergold = ""
        self.tabtype = ""
        self.tabby = ""
        self.tortie = ""
        self.point = ""
        self.lowwhite = ""
        self.karpati = ""
        self.specwhite = ""

        self.eartype = ""
        self.tailtype = ""
        self.bobtailnr = 0
        self.pawtype = ""
        self.furtype = []

        self.vitiligo_string = ""
        self.mutant_red = ""

        self.def_tortie_low_patterns = ['DELILAH', 'MOTTLED', 'EYEDOT', 'BANDANA', 'SMUDGED', 'EMBER', 'BRINDLE', 'SAFI', 'BELOVED', 'BODY', 
                                    'SHILOH', 'FRECKLED']
        self.def_tortie_mid_patterns = ['ONE', 'TWO', 'SMOKE', 'MINIMALONE', 'MINIMALTWO', 'MINIMALTHREE', 'MINIMALFOUR', 'OREO', 'CHIMERA',
                                'CHEST', 'GRUMPYFACE', 'SIDEMASK', 'PACMAN', 'BRIE' ,'ORIOLE', 'ROBIN', 'PAIGE', 'HEARTBEAT']
        self.def_tortie_high_patterns = ['THREE', 'FOUR', 'REDTAIL', 'HALF', 'STREAK', 'MASK', 'SWOOP', 'ARMTAIL', 'STREAMSTRIKE', 'DAUB',
                                'ROSETAIL', 'DAPPLENIGHT', 'BLANKET']

    def get_x_colours(self):
        self.x_colours = [x for x in self.sexgene if x != "Y"]
        if not self.x_colours:
            self.x_colours = ["o"]

    def reset(self):
        self.length = ""

        self.highwhite = ""
        self.fade = ""
        self.colour = ""
        self.silvergold = ""
        self.tabtype = ""
        self.tabby = ""
        self.tortie = ""
        self.point = ""
        self.lowwhite = ""
        self.karpati = ""
        self.specwhite = ""

        self.eartype = ""
        self.tailtype = ""
        self.bobtailnr = 0
        self.pawtype = ""
        self.furtype = []

        self.vitiligo_string = ""
        self.mutant_red = ""
        self.get_x_colours()
        
    def FurtypeFinder(self):
        furtype = []
        
        if self.lykoi[0] == "ly":
            furtype.append("sparse")
        
        if self.wirehair[0] == "Wh" and self.ruhr != ["Hrbd", "hrbd"]:
            if len(furtype)>0:
                furtype.append(", ")
            else:
                furtype.append("wiry")
        
        if self.laperm[0] == "Lp" or self.cornish[0] == "r" or self.urals[0] == "ru" or self.tenn[0] == "tr" or self.fleece[0] == "fc" or self.sedesp[0] == "Se" or self.sedesp[0] == "re" or self.ruhr == ["Hrbd", "hrbd"]:
            if len(furtype)>0:
                furtype.append(", ")

            if self.ruhr[0] == "Hrbd" and self.ruhrmod != ["hi", "hi"]:
                furtype.append("patchy ")
            
            if self.ruhr[0] != "Hrbd":
                furtype.append("rexed")
            else:
                furtype.append("brush-coated")
        
        if self.satin[0] == "st" or self.tenn[0] == "tr":
            furtype.append(" satin")
        elif self.glitter[0] == "gl" and self.agouti[0] != "a":
            furtype.append(" shiny")

        if len(furtype)>0:
            furtype.append(" fur")
        
        if self.ruhr[1] == "Hrbd" or (self.ruhr == ["Hrbd", "hrbd"] and self.ruhrmod[0] == "ha") or self.sedesp == ["hr", "hr"]:
            self.length = "hairless"
            furtype = []
        elif self.sedesp[0] == "hr":
            self.length = 'fur-pointed'
        elif self.furLength[0] == "l":
            if self.longtype == "medium":
                self.length = "mediumhaired"
            else:
                self.length = "longhaired"
        else:
            self.length = "shorthaired"

        if(len(furtype)==0):
            furtype.append("")
        self.furtype = furtype
    def MainColourFinder(self):
        colour = ""
        tortie = ""

        if('o' not in self.x_colours):
            if(self.dilute[0] == "d"):
                if(self.pinkdilute[0] == "dp"):
                    colour = "ivory"
                else:
                    colour = "cream"
                    if is_today(SpecialDate.APRIL_FOOLS) and "Mr" in self.april_fools.get("mineral_red", []):
                        if self.rufousing > 5:
                            colour = "sulphur"
                        elif self.rufousing > 2:
                            colour = "sandstone"
                        else:
                            colour = "calcite"

                if(self.dilutemd[0] == "Dm"):
                    colour += " apricot"
            else:
                if(self.pinkdilute[0] == "dp"):
                    colour = "honey"
                else:
                    colour = "red"
                    if is_today(SpecialDate.APRIL_FOOLS) and "Mr" in self.april_fools.get("mineral_red", []):
                        if self.rufousing > 5:
                            colour = "cinnabar"
                        elif self.rufousing > 2:
                            colour = "jasper"
                        else:
                            colour = "citrine"
        else:
            if(self.dilute[0] == "d"):
                if(self.eumelanin[0] == "B"):
                    if(self.pinkdilute[0] == "dp"):
                        colour = "platinum"
                    else:
                        colour = "blue"
                elif(self.eumelanin[0] == "b"):
                    if(self.pinkdilute[0] == "dp"):
                        colour = "lavender"
                    else:
                        colour = "lilac"
                else:
                    if(self.pinkdilute[0] == "dp"):
                        colour = "beige"
                    else:
                        colour = "fawn"
                if is_today(SpecialDate.APRIL_FOOLS) and "Pb" in self.april_fools.get("peacock_blue", []):
                    colour = "peacock " + colour

                if(self.dilutemd[0] == "Dm"):
                    colour += " caramel"
            else:
                if(self.pinkdilute[0] == "dp"):
                    if(self.eumelanin[0] == "B"):
                        colour = "dove"
                    elif(self.eumelanin[0] == "b"):
                        colour = "champagne"
                    else:
                        colour = "buff"
                else:
                    if(self.eumelanin[0] == "B"):
                        colour = "black"
                    elif(self.eumelanin[0] == "b"):
                        colour = "chocolate"
                    else:
                        colour = "cinnamon"

        if len(set(self.x_colours)) > 1:
            tortie = "tortie "

        self.colour = colour
        if(tortie != "" and self.brindledbi):
            tortie = "brindled bicolour "
        self.tortie = tortie
    def WhiteFinder(self):
        if self.white[1] in ["ws", 'wt'] or 'NoDBE' not in self.pax3:
            self.highwhite = "white and "
        
        elif(self.white[0] in ['ws', 'wt'] and self.whitegrade > 1):
            self.lowwhite = "and white "
            
        
        if(self.white[0] == "wg"):
            self.specwhite = "white gloves"
        elif(self.white[0] == 'wt' or self.white[1] == 'wt'):
            self.specwhite = "a white dorsal stripe"        
    def PointFinder(self):
        self.point = ""

        if(self.pointgene[0] == 'cb'):
            if(self.pointgene[1] == 'cs'):
               self.point = "mink "
            elif(self.pointgene[1] == 'cm'):
                self.point = "burmocha "
            else:
                self.point = "sepia "
        elif(self.pointgene[0] == 'cs'):
            if(self.pointgene[1] == 'cm'):
                self.point = "siamocha "
            else:
                self.point = "point "
        elif(self.pointgene[0] == 'cm'):
            self.point = "mocha "

        if(self.point != ''):
            if(self.colour == 'red'):
                if(self.point != "sepia " and self.point != "burmocha " and self.point != "mocha "):
                    self.colour = 'flame'
            elif(self.colour == 'black'):
                if(self.point == "sepia " or self.point == "burmocha " or self.point == "mocha "):
                    self.colour = 'sable'
                    if(self.point == "sepia "):
                        self.point = ''
                else:
                    self.colour = 'seal'
    def ExtFinder(self):
        if ('o' in self.x_colours):
            if(self.ext[0] == 'ec'):
                if(self.colour == ''):
                    self.tortie = " " + self.tortie
                self.colour = 'agouti carnelian'
                if(self.agouti[0] == 'a'):
                    self.colour = "non" + self.colour
                if(self.dilute[0] == 'd' or self.pinkdilute[0] == 'dp'):
                    self.colour = "light " + self.colour
            
            elif(self.ext[0] == 'er'):
                self.colour += ' russet'
            elif(self.ext[0] == 'ea'):
                if(self.dilute[0] == 'd' or self.pinkdilute[0] == 'dp'):
                    self.colour += " light"
                self.colour += ' amber'
    def KarpFadeFinder(self):
        self.karpati = ""
        self.fade = ""

        if(self.karp[0] == 'K'):
            self.karpati = "karpati "
        if(self.white[0] == 'wsal'):
            self.karpati += "salmiak "
        
        if(self.bleach[0] == "lb"):
            self.fade = "bleached "
        elif(self.ghosting[0] == "Gh"):
            self.fade = "faded "
    def SolidWhite(self, pattern=None):
        if (self.white[0] == "W" or pattern == ['FULLWHITE'] or self.pointgene[0] == "c" or (self.brindledbi and 'o' not in self.x_colours)) or ('DBEalt' not in self.pax3 and 'NoDBE' not in self.pax3):
            self.highwhite = ""
            self.fade = ""
            if(self.pointgene[0] == "c"):
                self.colour = "albino"
            else:
                self.colour = "white"
            self.silvergold = ""
            self.tabtype = ""
            self.tabby = ""
            self.tortie = ""
            self.point = ""
            self.lowwhite = ""
            self.highwhite = ""
            self.karpati = ""
            self.specwhite = ""
            self.vitiligo_string = ""
            self.mutant_red = ""
    def SilverGoldFinder(self):
        self.silvergold = ""

        if ((self.agouti[0] == 'a' or self.ext[0] == 'Eg') and 'o' in self.x_colours):
            if(self.silver[0] == 'I'):
                if(self.wideband > 13):
                    self.silvergold = 'masked silver '
                else:
                    self.silvergold += 'smoke '
        else:
            if(self.silver[0] == 'I'):
                if(self.corin[0] in ['sg', 'sh'] or (self.ext[0] != 'ec' and self.ext[1] == 'ec')):
                    self.silvergold = 'bimetallic '
                elif(self.corin[0] == 'fg'):
                    self.silvergold = 'silver copper '
                elif ('o' not in self.x_colours):
                    self.silvergold = 'cameo '
                else:
                    self.silvergold = 'silver '
                if self.pseudomerle:
                    self.silvergold += "pseudo-merle "
            elif (self.corin[0] == 'sg'): 
                self.silvergold = 'extreme sunshine '
            elif (self.wideband > 11):
                self.silvergold = 'golden '
            elif(self.corin[0] == 'sh'):
                if self.agouti[1] == "a":
                    self.silvergold = "dark "
                self.silvergold += 'sunshine '
            elif(self.corin[0] == 'fg'):
                self.silvergold = 'flaxen gold '
    def TabbyFinder(self):
        self.tabby = ""
        self.tabtype = ""

        if (self.ext[0] == 'Eg' and 'o' in self.x_colours and self.agouti[0] != 'a'):
            self.tabtype += 'grizzled '
        if (self.agouti == ['Apb', 'Apb'] and 'o' in self.x_colours):
            self.tabtype += 'twilight '
        if (self.agouti[0] == 'Apb' and 'o' in self.x_colours):
            self.tabtype += 'charcoal '

        if(self.tabtype == ' '):
            self.tabtype = ''

        def FindPattern():
            if(self.ticked[0] != 'ta' or self.wideband > 14):
                if(self.wideband > 14):
                    self.tabby = 'chinchilla'
                elif(self.ticked[1] == 'Ta' or not self.breakthrough):
                    if (self.wideband > 11):
                        self.tabby = 'shaded'
                    elif(self.ticksum > 7):
                        self.tabby = 'agouti'
                    else:
                        self.tabby = 'ticked'
                else:
                    if(self.mack[0] == 'mc'):
                        self.tabby = 'ghost-patterned'
                    elif(self.spotsum > 5):
                        self.tabby = 'servaline'
                    else:
                        if(self.spotsum > 2):
                            self.tabby = 'broken '
                        self.tabby += 'pinstripe'
            elif(self.mack[0] == 'mc'):
                self.tabby = 'blotched'
                if self.sheeted:
                    self.tabby = "sheeted " + self.tabby
            elif(self.spotsum > 5):
                self.tabby = 'spotted'
            else:
                if(self.spotsum > 2):
                    self.tabby = 'broken '
                self.tabby += 'mackerel'
            
            if self.ticked[0] == 'ta' and self.wideband < 15 and self.mack == ["mcs", "mc"] and self.swirled:
                self.tabby = "swirled " + self.tabby
            
            if(self.tabby != "" and (self.bengsum > 3 or self.sokoke > 5)):
                if(self.bengsum > 3):
                    if(self.tabby == "spotted"):
                        self.tabby = "rosetted"
                    if(self.tabby == "swirled spotted"):
                        self.tabby = "sparbled"
                    elif(self.tabby == "broken mackerel"):
                        self.tabby = "broken braided"
                    elif(self.tabby == "mackerel"):
                        self.tabby = "braided"
                    elif("blotched" in self.tabby):
                        self.tabby = self.tabby.replace("blotched", "marbled")

                    elif(self.tabby == "servaline"):
                        self.tabby += "-rosetted"
                    elif('pinstripe' in self.tabby):
                        self.tabby += "-braided"
                    elif(self.tabby == "ghost-patterned"):
                        self.tabby = "ghost marble"
                elif(self.tabby == 'blotched'):
                    self.tabby = 'sokoke'
            
        if('o' not in self.x_colours or self.agouti[0] != 'a' or self.tabtype != "" or self.ext[0] not in ['Eg', 'E']):
            FindPattern()
        
        if(self.tortie != '' and self.tabby != '' and self.tortie != "brindled bicolour "):
            self.tortie = ' torbie '
        elif(self.tabby != '' and self.point not in ['point ', 'mink ', 'siamocha ']):
            self.tabby += ' tabby '
        elif(self.tabby != ''  and self.point in ['point ', 'mink ', 'siamocha ']):
            if ('o' in self.x_colours):
                self.tabby += ' lynx '
            else:
                self.tabby += " "
    def EarFinder(self):
        self.eartype = ""

        if self.fourear[0] == "dup":
            self.eartype = "four "

        if self.fold[0] == 'Fd':
            self.eartype += "folded "
        if self.curl[0] == 'Cu':
            if self.fold[0] != 'Fd':
                self.eartype += "curled "
            self.eartype += "back "

        if self.eartype:
            self.eartype += "ears"
        
    def LegFinder(self):
        self.pawtype = ""

        if(self.munch[0] == 'Mk'):
            self.pawtype = "short legs"
        
        if(self.poly[0] == 'Pd'):
            if(self.pawtype != ""):
                self.pawtype += ", "
            
            self.pawtype += 'extra toes'
    def TailFinder(self):
        self.tailtype = ""

        if(self.manx[0] != 'M' or (self.manxtype != 'rumpy' and self.manxtype != 'stumpy' and self.manxtype != 'riser')):
            if(self.kab[0] == 'kab' or self.toybob[1] == 'Tb' or self.kub[0] == 'Kub' or self.jbob[0] == 'jb'):
                self.tailtype = 'stubby, pom-pom '
                self.bobtailnr = 2
            else:
                if(self.jbob[1] == 'jb' or self.toybob[0] == 'Tb'):
                    self.tailtype = 'kinked, '
                if(self.manx[0] == 'Ab' or self.toybob[0] == 'Tb' or self.jbob[1] == 'jb' or (self.manx[0] == 'M' and self.manxtype == 'stubby')):
                    self.tailtype += "short "
                    self.bobtailnr = 3
                    if self.manx[0] == 'Ab' and (self.manxtype == 'rumpy' or self.manxtype == 'riser'):
                        self.bobtailnr = 2
                    elif (self.manxtype == 'long' or self.manxtype == 'most') or (self.manx[0] == 'M' and self.manxtype == 'stubby'):
                        self.bobtailnr = 4
                elif(self.manx[0] == 'M' and self.manxtype == 'most'):
                    self.tailtype += 'somewhat shortened '
                    self.bobtailnr = 5
                
                if(self.ring[0] == 'rt'):
                    self.tailtype = 'curled ' + self.tailtype
        elif(self.manx[0] == 'M'):
            if(self.manxtype == 'stumpy'):
                self.tailtype = 'stubby '
                self.bobtailnr = 3
            elif(self.manxtype == 'riser'):
                self.tailtype = 'stubby, barely visible '
                self.bobtailnr = 1
            elif(self.manxtype == 'rumpy'):
                self.tailtype = 'no '
                self.bobtailnr = 1

        if is_today(SpecialDate.APRIL_FOOLS):
            if "Pc" in self.april_fools.get("polycaudal", []) and self.tailtype != "no ":
                self.tailtype = "double " + self.tailtype
        if(self.tailtype != ''):
            self.tailtype += "tail"
    
    def is_cryptic(self, all_rev=False):
        if not hasattr(self, "x_colours"):
            self.get_x_colours()
        for i, x in enumerate(self.x_colours[:-1]):
            if self.x_colours[0] == self.x_colours[-1]:
                break
            if str(i) not in self.tortiepattern:
                self.tortiepattern[str(i)] = self.ChooseTortiePattern()
            if "CRYPTIC" not in self.tortiepattern[str(i)][0] and not all_rev or self.tortiepattern[str(i)][0] != "revCRYPTIC" and all_rev:
                return False
        if not all_rev or self.tortiepattern:
            return True
        return False

    def PhenotypeOutput(self, pattern=None, gender=None, chimera=False):
        self.reset()
        self.FurtypeFinder()
        self.MainColourFinder()
        self.PointFinder()
        self.ExtFinder()
        self.KarpFadeFinder()
        self.WhiteFinder()
        self.SilverGoldFinder()
        self.TabbyFinder()

        self.EarFinder()
        self.TailFinder()
        self.LegFinder()

        if (self.vitiligo):
            self.vitiligo_string = 'vitiligo'
        if (self.specialred and ('O' in self.x_colours or self.ext[0] not in ["Eg", "E"])):
            mut_red_desc = {
                "cinnamon" : " ('pseudo-cinnamon')",
                "blue-tipped" : " (grey-tipped)",
                "blue-red" : " ('red-on-blue')"
            }
            self.mutant_red = mut_red_desc.get(self.specialred, "")
            
        if is_today(SpecialDate.APRIL_FOOLS):
            if "Dg" in self.april_fools.get("danish_green", []):
                self.colour = "Danish green " + self.colour

        if(self.is_cryptic(True) and self.tortie != "brindled bicolour "):
            self.tortie = ""
            self.WhiteFinder()
            self.TabbyFinder()
        self.SolidWhite(pattern=pattern)

        if is_today(SpecialDate.APRIL_FOOLS) and "Bs" in self.april_fools.get("black_spotting", []):
                self.colour = self.colour.replace("white", "black")
                self.highwhite = self.highwhite.replace("white", "black")
                self.lowwhite = self.lowwhite.replace("white", "black")
                self.specwhite = self.specwhite.replace("white", "black")
            
        eyes = ""

        furtype = ""
        for i in self.furtype:
            furtype += i

        if(self.lefteye == self.righteye):
            eyes = self.lefteye + " eyes"
        else:
            eyes = "one " + self.lefteye + " eye, one " + self.righteye + " eye"
        
        if(self.extraeye):
            eyes += f" and {self.extraeyecolour.lower()} sectoral heterochromia"

        withword = self.specwhite
        if (self.eartype !="" or self.tailtype!="" or self.pawtype!="" or furtype!="" or self.vitiligo_string != ""):
            withword += ", " + self.vitiligo_string + ", " + furtype + ", " + self.eartype + ", " + self.tailtype + ", " + self.pawtype
            while(withword[0] == ","):
                withword = withword[2:]
            while(withword[(len(withword)-2)] == ","):
                withword = withword[:(len(withword)-2)]
            nochange = False
            while(nochange == False):
                withword = withword.replace(", , ", ", ")
                if(withword == withword.replace(", , ", ", ")):
                    nochange = True

        if(withword != ""):
            withword += " and "    

        withword = " with " + withword + eyes.lower()

        if gender:
            sexstring = i18n.t("general." + gender)
        elif 'tom' in self.sex and 'Y' in self.sexgene:
            sexstring = "male"
        elif 'molly' in self.sex and 'Y' not in self.sexgene:
            sexstring = "female"
        else:
            sexstring = "intersex"

        if chimera:
            sexstring = "chimera " + sexstring

        breed = find_my_breed(self)
        if breed:
            breed = " " + breed + " "
        
        outputs = self.length + " " + self.highwhite + self.fade + self.colour + self.mutant_red + " " + self.silvergold + self.tabtype + self.tabby + self.tortie + self.point + self.lowwhite + self.karpati + breed + sexstring + withword
        
        while "  " in outputs:
            outputs = outputs.replace("  ", " ")

        return outputs
    
    def GetTabbySprite(self, special=None):
        all_patterns = []

        if (special == 'redbar'):
            all_patterns = ['reduced barring']
        elif (special == 'ghost'):
            all_patterns = ['normal barring']
        elif self.ticked[1] == "Ta" or (not self.breakthrough and self.ticked[0] == "Ta"):
            if (self.ticktype == "agouti"):
                all_patterns = ['agouti']
            elif (self.ticktype == 'reduced barring'):
                all_patterns = ['reduced ticked']
            else:
                all_patterns = ['ticked']
        elif (self.ticked[0] == "Ta"):
            if (self.bengtype == "normal markings"):
                if (self.spotsum == 4):
                    all_patterns = ['broken pinstripe', 'breakthrough barring']
                elif (self.spotsum < 6):
                    all_patterns = ['pinstripe', 'breakthrough barring']
                else:
                    all_patterns = ['servaline', 'breakthrough barring']
            else:
                if (self.spotsum == 4):
                    all_patterns = ['broken pinstripe braided', 'breakthrough barring']
                elif (self.spotsum < 6):
                    all_patterns = ['pinstripe braided', 'breakthrough barring']
                else:
                    all_patterns = ['leopard', 'breakthrough barring']
        elif (self.mack[0] == "mc"):
            if (self.bengtype == "normal markings"):
                all_patterns = ['blotched', 'blotched barring']
            elif self.bengtype == "mild bengal":
                all_patterns = ["marbled", "marbled", 'blotched barring']
            else:
                all_patterns = ['marbled', 'blotched barring']
        elif self.mack == ["mcs", "mc"] and self.swirled:
            if (self.bengtype == "normal markings"):
                if (self.spotsum < 3):
                    all_patterns = ['atypical mackerel', 'normal barring']
                elif (self.spotsum < 6):
                    all_patterns = ['atypical broken mackerel', 'normal barring']
                else:
                    all_patterns = ['atypical spotted', 'normal barring']
            elif (self.bengtype == "mild bengal"):
                if (self.spotsum < 3):
                    all_patterns = ['atypical braided', 'normal barring']
                elif (self.spotsum < 6):
                    all_patterns = ['broken braided', 'normal barring']
                else:
                    all_patterns = ['partial rosetted', 'normal barring']
            else:
                if (self.spotsum < 3):
                    all_patterns = ['atypical braided', 'normal barring']
                elif (self.spotsum < 6):
                    all_patterns = ['broken braided', 'normal barring']
                else:
                    all_patterns = ['rosetted', 'normal barring']
        else:
            if (self.bengtype == "normal markings"):
                if (self.spotsum < 3):
                    all_patterns = ['mackerel', 'normal barring']
                elif (self.spotsum < 6):
                    all_patterns = ['broken mackerel', 'normal barring']
                else:
                    all_patterns = ['spotted', 'normal barring']
            elif (self.bengtype == "mild bengal"):
                if (self.spotsum < 3):
                    all_patterns = ['braided', 'normal barring']
                elif (self.spotsum < 6):
                    all_patterns = ['broken braided', 'normal barring']
                else:
                    all_patterns = ['partial rosetted', 'normal barring']
            else:
                if (self.spotsum < 3):
                    all_patterns = ['braided', 'normal barring']
                elif (self.spotsum < 6):
                    all_patterns = ['broken braided', 'normal barring']
                else:
                    all_patterns = ['rosetted', 'normal barring']

        if all_patterns[0] != "agouti":
            if self.bengtype != "normal markings":
                tail = "bengal tail"
            else:
                if self.mack[0] == "mc":
                    tail = "blotched tail"
                else:
                    tail = "mackerel tail"
            all_patterns.append(tail)

            if self.wbtype == "chinchilla" or self.corin[0] == "sg":
                all_patterns.insert(0, "agouti")

        return all_patterns
  
    def ChooseTortiePattern(self, spec = None):
        self.def_tortie_low_patterns = ['DELILAH', 'MOTTLED', 'EYEDOT', 'BANDANA', 'SMUDGED', 'EMBER', 'BRINDLE', 'SAFI', 'BELOVED', 'revBODY', 
                                'MINIMALONE', 'MINIMALTWO', 'SHILOH', 'FRECKLED', "revWILDFIRE"]
        self.def_tortie_mid_patterns = ['ONE', 'TWO', 'SMOKE', 'MINIMALTHREE', 'MINIMALFOUR', 'revOREO', "CHIMERA", 'CHEST', 'GRUMPYFACE', 
                                'SIDEMASK', 'PACMAN', 'BRIE' ,'ORIOLE', 'ROBIN', 'PAIGE', 'HEARTBEAT', "TURTLECRAWL", "LARKPETAL",
                                "MILQUE"]
        self.def_tortie_high_patterns = ['THREE', 'FOUR', 'REDTAIL', 'STREAK', 'MASK', 'SWOOP', 'ARMTAIL', 'STREAMSTRIKE', 'DAUB',
                                'ROSETAIL', 'DAPPLENIGHT', 'BLANKET', "CHERRYTAIL", "POWDERSNOW", "TAILTIPREVERSE_T",
                                "UNDERTAIL_T"]
        if random() < 0.2:
            self.def_tortie_low_patterns += ["FRECKLED_SMOKE", "SMOKING_EMBER", "MINIMAL_ONETWO", "MASKED_SHILOH", "FRECKLED_SAFI",
                                             "SMUDGED_SMOKE", "SMUDGED_SAFI", "BRIE_ONE", "DENSE_BRINDLE", "MINIMAL_ORIOLE", "FRECKLE_LINER",
                                             "SMALL_LINED"]
            self.def_tortie_mid_patterns += ["MASKED_ROBIN", "MASKED_ONE", "RED_SIDE", "RED_ROBIN", "BIRD_TIME", "FRECKLED_BELOVED",
                                             "MINIMAL_TWOTHREE", "MINIMAL_THREEFOUR", "MINIMAL_ALL", "ROBIN_SAFI", "FRECKLED_BIRD",
                                             "FRECKLED_STREAM", "FRECKLED_GRUMP", "FRECKLED_BLANKET", "ARMTAIL_SMOKE", "GRUMPY_SMOKE",
                                             "DAUB_SAFI", "EYEDOT_ONE", "SHILOH_FOUR", "DEARHEART", "EXPANDED_CHIMERA", "BELOVED_BIRD",
                                             "MOTTLED_SHILOH", "SOL", "OC_TIME", "BLAZING_HEART", "SATURN", "RISING_FIRE", "SIDEPETAL",
                                             "STROKE", "BRISTLE", "revBLAZING_FIRE", "PHANTOM_MASK", "STARRYNIGHT", "VALENTINES"]
            self.def_tortie_high_patterns += ["MASKED_TAIL", "revFRECKLED_OREO", "PIECEMEAL", "ROBIN_TAIL", "ARMTAIL_ONE", "CHIMERA_THREE",
                                              "MOTTLED_THREE", "PATCHY_OREO", "ONE_DELILAH", "PANTS_FACE", "TWO_TURTLE", "POWDER_HEART",
                                              "SOCKS", "COZY", "FIVE", "revONESIE", "MULLETED", "ROSE-FOUR"]
            self.def_tortie_high_patterns += ["HALF"]
        tortie_low_patterns = self.def_tortie_low_patterns
        tortie_mid_patterns = self.def_tortie_mid_patterns
        tortie_high_patterns = self.def_tortie_high_patterns
        tiny_patches = ["BACKSPOT", "SADDLE_SMALL", "BEARD", "BELLY", "BIB", "revBLACKSTAR", "BLAZE", "BLAZE_MIN", "BLAZEMASK", "revBOOTS", "CHESTSPECK", "ESTRELLA",
                        "EYEBAGS", "revEYESPOT", "revHEART", "HONEY", "LEFTEAR_MID", "LEFTEAR_MOSTLY", "LEFTEAR_RING", "LEFTEAR_TIP", "LEFTEAR", "LITTLE", "PAWS", "REVERSEEYE", "REVERSEHEART", 
                        "RIGHTEAR_MID", "RIGHTEAR_MOSTLY", "RIGHTEAR_RING", "RIGHTEAR_TIP", "RIGHTEAR", "SCOURGE", "SPARKLE", "revTAIL", 'revTAILTWO', "TAILTIP", "TEARS", "TIP",
                        "TOES", "TOESTAIL", "MIDTOESTAIL", "MINTOESTAIL", "VEE", "HELMET", "TAILTIP_T", "PAW_FR_T", "PAW_FL_CLOVERTAIL", "PAW_BR_WING", "PAW_BL_SPLOTCH", "UNDERPAWS_T", "BELLY_T", "BOTHEARS_T", 
                        "EYELINER_T", "LEAKY_EYE", "REV_SHOOTINGSTAR", "TAIL_MID_RING", "TAIL_HIGH_RING", "TAIL_LOW_RING"]
        
                
        chosen = []

        if spec == 'merle':
            chosen.append(choice([choice(tortie_low_patterns), choice(tortie_low_patterns), choice(tortie_mid_patterns), choice(tortie_mid_patterns), choice(tiny_patches), choice(tiny_patches), choice(tiny_patches), choice(tiny_patches), choice(tiny_patches), choice(tiny_patches)]))

        elif spec:
            chosen.append((choice([choice(tortie_high_patterns), choice(tortie_high_patterns), choice(tortie_mid_patterns), choice(tortie_mid_patterns), choice(tortie_low_patterns)])).replace("rev", ""))

        elif randint(1, self.odds['cryptic_tortie']) == 1:
            chosen.append('CRYPTIC')
            
        else:
            for i in range(choice([1, 1, 1, 1, 1, 2, 2, 3])):
                tortie_low_patterns = self.def_tortie_low_patterns
                tortie_mid_patterns = self.def_tortie_mid_patterns
                tortie_high_patterns = self.def_tortie_high_patterns

                if randint(1, 15) == 1 or (i > 0 and randint(1, 10) == 1):
                    tortie_low_patterns = ["BOWTIE", "BROKENBLAZE", "BUZZARDFANG", "revCOWTWO", "FADEBELLY", "FADESPOTS", "FOG", "revLOVEBUG", 
                                           "MITAINE", "revPEBBLESHINE", "revPIEBALD", "SAVANNAH", "ANGEL"]*2 + tiny_patches
                    tortie_mid_patterns = ["revAPPALOOSA", "BLOSSOMSTEP", "BOWTIE", "revBROKEN", "revBUB", "BULLSEYE", "revBUSTER", 
                                        "BUZZARDFANG", "revCOW", "revCOWTWO", "DAMIEN", "DAPPLEPAW", "DIVA", "FCTWO", "revFINN", 
                                        "FRECKLES", "revGLASS", "HAWKBLAZE", "revLOVEBUG", "MITAINE", "PAINTED", "PANTSTWO", 
                                        "revPEBBLE", "revPIEBALD", "ROSINA", "revSHOOTINGSTAR", "SPARROW", "WOODPECKER", "TWO_SPOT",
                                        "AMORE", "HOTTOPIC"]*2 + tiny_patches
                    tortie_high_patterns = ["revANY", "revANYTWO", "BLOSSOMSTEP", "revBUB", "revBUDDY", "revBUSTER", "revCAKE", 
                                        "revCOW", "revCURVED", "DAPPLEPAW", "FCTWO", "FAROFA", "revGOATEE", "revHALFFACE", 
                                        "HAWKBLAZE", "LILTWO", "MISS", "MISTER", "revMOORISH", "OWL", "PANTS", "revPRINCE", 
                                        "REVERSEPANTS", "RINGTAIL", "SAMMY", "SKUNK", "SPARROW", "TOPCOVER", "VEST", "WINGS",
                                        "ROSINA_REDUCED", "BIBFULL_T"]*2 + tiny_patches
                elif i > 0 and randint(1, 3) == 1:
                    tortie_low_patterns = tiny_patches
                    tortie_mid_patterns = tiny_patches
                    tortie_high_patterns = tiny_patches

                if(self.white[1] == "ws" or self.white[1] == "wt"):
                    if self.whitegrade > 2:
                        if(randint(1, 10) == 1):
                            chosen.append(choice(tortie_low_patterns))
                        elif(randint(1, 5) == 1):
                            chosen.append(choice(tortie_mid_patterns))
                        else:
                            chosen.append(choice(tortie_high_patterns))
                    else:
                        if(randint(1, 7) == 1):
                            chosen.append(choice(tortie_low_patterns))
                        elif(randint(1, 3) != 1):
                            chosen.append(choice(tortie_mid_patterns))
                        else:
                            chosen.append(choice(tortie_high_patterns))
                elif(self.white[0] == 'ws' or self.white[0] == 'wt'):
                    if self.whitegrade > 3:
                        if(randint(1, 7) == 1):
                            chosen.append(choice(tortie_high_patterns))
                        elif(randint(1, 3) != 1):
                            chosen.append(choice(tortie_mid_patterns))
                        else:
                            chosen.append(choice(tortie_low_patterns))
                    else:
                        if(randint(1, 10) == 1):
                            chosen.append(choice(tortie_high_patterns))
                        elif(randint(1, 5) == 1):
                            chosen.append(choice(tortie_mid_patterns))
                        else:
                            chosen.append(choice(tortie_low_patterns))
                else:
                    if(randint(1, 15) == 1):
                        chosen.append(choice(tortie_high_patterns))
                    elif(randint(1, 7) == 1):
                        chosen.append(choice(tortie_mid_patterns))
                    else:
                        chosen.append(choice(tortie_low_patterns))

                if randint(1, round(15/((i+1)*2))) == 1:
                    if 'rev' in chosen[-1]:
                        chosen[-1] = chosen[-1].replace('rev', '')
                    else:
                        chosen[-1] = 'rev' + chosen[-1]

        return chosen

    def SpriteInfo(self, moons, x_colour=None):
        self.basecolour = ""
        self.tabbyunders = []
        self.secondarycolour = ""
        self.caramel = ""
        self.peacock = False
        self.mineral = False

        if x_colour is None:
            self.get_x_colours()
            x_colour = self.x_colours[-1]

        if self.silver[0] == 'I' and self.pseudomerle and self.merlepattern is None: # pylint: disable=access-member-before-definition
            self.merlepattern = self.ChooseTortiePattern(spec = 'merle')

        if self.white[0] == "W" or self.pointgene[0] == "c" or ('DBEalt' not in self.pax3 and 'NoDBE' not in self.pax3) or (self.brindledbi and self.specialred not in ["blue-tipped", "blue-red", "cinnamon"] and (x_colour == "O" or (self.ext[0] == 'ea' and ((moons > 11 and self.agouti[0] != 'a') or (moons > 35))) or (self.ext[0] == 'er' and moons > 23) or (self.ext[0] == 'ec' and (self.agouti[0] != 'a' or moons > 5)))):
            self.secondarycolour = "white"
            self.basecolour = self.secondarycolour
        elif x_colour == "O" or (self.ext[0] == 'er' and moons > 23) or (self.ext[0] == 'ec' and moons > 0 and (self.agouti[0] != 'a' or moons > 5)):
            main = self.FindRed(self, moons)
            self.basecolour = main[0]
            self.secondarycolour = main[1]
            self.tabbyunders = [main[2], main[3]]
        elif x_colour == "o":
            main = self.FindBlack(self, moons)
            self.basecolour = main[0]
            self.secondarycolour = main[1]
            self.tabbyunders = [main[2], main[3]]

    def FindEumUnders(self, genes, wideband, rufousing, unders_ruf):
        if(genes.dilute[0] == "d"):
            if(genes.pinkdilute[0] == "dp"):
                colour = "ivory"
            else:
                colour = "cream"
        else:
            if(genes.pinkdilute[0] == "dp"):
                colour = "honey"
            else:
                colour = "red"
        

        if wideband in ["chinchilla", "shaded"]:
            colour = "lightbasecolours0"
        elif unders_ruf == "rufoused":
            if colour != "red":
                colour = "low" + colour + "3"
            else:
                colour = rufousing + colour + "3"
        elif unders_ruf == "low":
            colour = colour + "low" + "shaded"
        elif rufousing != "rufoused":
            colour = colour + "low" + wideband
        else:
            colour = colour + "medium" + wideband
        
        return colour
    def GetSilverUnders(self, wideband):
        if wideband == "low":
           return 20
        elif wideband == "medium":
            return 40
        elif wideband == "high":
            return 60
        elif wideband == "shaded":
            return 80
        else:
            return 100
    def GetRedUnders(self, wideband):
        if wideband == "low":
           return 20
        elif wideband == "medium":
            return 30
        elif wideband == "high":
            return 40
        elif wideband == "shaded":
            return 50
        else:
            return 60

    def FindBlack(self, genes, moons):
        unders_colour = ""
        unders_opacity = 0
        self.caramel = "caramel" if genes.dilute[0] == "d" and genes.dilutemd[0] == 'Dm' else ""
        if genes.eumelanin[0] == "bl":
            if genes.dilute[0] == "d":
                if(genes.pinkdilute[0] == "dp"):
                    colour = "beige"
                else:
                    colour = "fawn"
            else:
                if(genes.pinkdilute[0] == "dp"):
                    colour = "buff"
                else:
                    colour = "cinnamon"
        elif genes.eumelanin[0] == "b":
            if genes.dilute[0] == "d":
                if(genes.pinkdilute[0] == "dp"):
                    colour = "lavender"
                else:
                    colour = "lilac"
            else:
                if(genes.pinkdilute[0] == "dp"):
                    colour = "champagne"
                else:
                    colour = "chocolate"
        else:
            if (genes.dilute[0] == "d"):
                if(genes.pinkdilute[0] == "dp"):
                    colour = "platinum"
                else:
                    colour = "blue"
            else:
                if(genes.pinkdilute[0] == "dp"):
                    colour = "dove"
                else:
                    colour = "black"

        if is_today(SpecialDate.APRIL_FOOLS) and "Pb" in self.april_fools.get("peacock_blue", []) and genes.dilute[0] == "d":
            self.peacock = True

        maincolour = colour + str(self.fur_shade)
        
        if (self.ext[0] == 'ea' and ((moons > 11 and self.agouti[0] != 'a') or (moons > 35))):
            return [maincolour] + self.FindRed(genes, moons)[1:]

        rufousing = ""
        banding = "low"
        alt_ruf = ""
        alt_band = ""
        
        if ('masked' in self.silvergold and genes.wideband > 15) or (genes.agouti[0] != "a" and genes.ext[0] != "Eg") or (genes.ext[0] not in ['Eg', 'E']):
            if genes.silver[0] == "I" or genes.brindledbi or (moons < 2 and genes.karp[0] == "K"):
                alt_ruf = "_silver"
                rufousing = "silver"
            elif genes.pointgene[0] != "C" or genes.agouti[0] == "Apb" or self.length in ["hairless", "fur-pointed"]:
                alt_ruf = f"_{int(genes.rufousing/4)}"
                rufousing = "low"
            else:
                alt_ruf = f"_{genes.rufousing}"
                rufousing = genes.ruftype

            if genes.wbtype != "chinchilla" and (genes.corin[0] == "sg" or genes.corin[0] == "fg" or (genes.corin[0] != "N" and genes.wbtype == "shaded")):
                alt_band = f"_{int(genes.wideband/8)+15}"
                banding = "chinchilla"
            elif genes.wbtype not in ["chinchilla", "shaded"] and (genes.corin[0] == "sh" or genes.ext[0] == 'ec' or (genes.ext[0] == 'ea' and (self.agouti[0] != "a" and moons > 3 or moons > 6))):
                alt_band = f"_{int(genes.wideband/5)+12}"
                banding = "shaded"
            else:
                alt_band = f"_{genes.wideband}"
                banding = genes.wbtype

            if rufousing == "silver":
                unders_colour = "lightbasecolours0"
                unders_opacity = self.GetSilverUnders(banding)
            else:
                unders_colour = self.FindEumUnders(genes, banding, rufousing, self.unders_ruftype)
                if self.unders_ruftype == "rufoused" or banding in ["medium", "high"]:
                    unders_opacity = 30
                else:
                    unders_opacity = 20
            
            colour = colour + alt_ruf + alt_band

            if (genes.ext[0] == 'ea' and ((moons > 7 and genes.agouti[0] != "a") or moons > 19)):
                colour = self.FindRed(genes, moons)[1]
            
        else:
            colour = maincolour
        self.banding = banding


        return [maincolour, colour, unders_colour, unders_opacity]
            
    def FindRed(self, genes, moons, special=None):
        unders_colour = 'lightbasecolours0'
        unders_opacity = 0
        maincolour = genes.ruftype
        if self.ext[0] == 'er':
            if(genes.eumelanin[0] == 'B'):
                maincolour = 'rufoused'
            elif(genes.eumelanin[0] == 'b'):
                maincolour = 'medium'
            else:
                maincolour = 'low'
        if(genes.dilute[0] == "d" or (genes.specialred == 'cameo' and genes.silver[0] == 'I') or self.merlepattern):
            if (genes.pinkdilute[0] == "dp") or (genes.dilute[0] == "d" and genes.specialred == 'cameo' and genes.silver[0] == 'I'):
                if genes.dilutemd[0] == "Dm":
                    colour = "ivory-apricot"
                else:
                    colour = "ivory"
            else:
                if genes.dilutemd[0] == "Dm" and not(genes.dilute[0] == "D" and (genes.specialred == 'cameo' or self.merlepattern)):
                    colour = "apricot"
                else:
                    colour = "cream"
        else:
            if(genes.pinkdilute[0] == "dp"):
                colour = "honey"
            else:
                colour = "red"

        if is_today(SpecialDate.APRIL_FOOLS) and "Mr" in self.april_fools.get("mineral_red", []):
            self.mineral = True
        
        maincolour += colour + str(self.fur_shade)
        
        rufousing = ""
        banding = ""
        alt_ruf = ""
        alt_band = ""

        if (genes.silver[0] == "I" and special != 'nosilver') or (moons < 2 and genes.karp[0] == "K") or (self.brindledbi):
            alt_ruf = "_silver"
            rufousing = "silver"
        elif genes.pointgene[0] not in ["C", "cm"] or special=='low':
            alt_ruf = f"_{int(genes.rufousing/4)}"
            rufousing = "low"
        else:
            alt_ruf = f"_{genes.rufousing}"
            rufousing = genes.ruftype

        if self.ext[0] == 'er':
            if(genes.eumelanin[0] == 'B'):
                alt_ruf = f"_{int(genes.rufousing/4)+6}"
                rufousing = "rufoused"
            elif(genes.eumelanin[0] == 'b'):
                alt_ruf = f"_{int(genes.rufousing/4)+3}"
                rufousing = "medium"
            else:
                alt_ruf = f"_{int(genes.rufousing/4)}"
                rufousing = "low"

        if special == "nosilver":
            alt_band = f"_{int(genes.wideband/5)+4}"
            banding = "medium"
        elif genes.wbtype != "chinchilla" and (genes.corin[0] == "sg" or genes.corin[0] == "fg" or (genes.corin[0] != "N" and genes.wbtype == "shaded")):
            alt_band = f"_{int(genes.wideband/8)+15}"
            banding = "chinchilla"
        elif genes.wbtype not in ["chinchilla", "shaded"] and (genes.corin[0] == "sh" or genes.wbtype == "shaded"):
            alt_band = f"_{int(genes.wideband/5)+12}"
            banding = "shaded"
        else:
            alt_band = f"_{genes.wideband}"
            banding = genes.wbtype
        self.banding = banding

        if colour == "apricot":
            if genes.ruftype != "rufoused":
                colour = "cream"
                if rufousing != "silver":
                    alt_ruf = f"_{genes.rufousing+3}"
            else:
                colour = "red"
                if rufousing != "silver":
                    alt_ruf = f"_{genes.rufousing-6}"
        elif colour == "ivory-apricot":
            if genes.ruftype != "rufoused":
                colour = "ivory"
                if rufousing != "silver":
                    alt_ruf = f"_{genes.rufousing+3}"
            else:
                colour = "honey"
                if rufousing != "silver":
                    alt_ruf = f"_{genes.rufousing-6}"

        if (genes.ext[0] == "ec" and genes.agouti[0] == "a" and 'o' in genes.x_colours):
            unders_opacity = 0
        elif rufousing == "silver" or (genes.ext[0] == "ec" and genes.agouti[0] != "a" and 'o' in genes.x_colours):
            unders_opacity = self.GetSilverUnders(banding)
        else:
            unders_opacity = self.GetRedUnders(banding)
            if genes.unders_ruftype == "rufoused":
                unders_opacity -= 20
            elif genes.unders_ruftype == "medium":
                unders_opacity -= 10
        colour = colour + alt_ruf + alt_band
        
        if(genes.specialred in ['blue-red', 'cinnamon']) or special == 'blue-tipped':
            colour = colour.replace('red', 'blue')
            colour = colour.replace('cream', 'lilac')
            colour = colour.replace('honey', 'dove')
            colour = colour.replace('ivory', 'lavender')
            if self.brindledbi:
                maincolour = "lightbasecolours0"
            elif genes.specialred == 'cinnamon':
                if('red' in maincolour):
                    maincolour = 'cinnamon3'
                elif('cream' in maincolour or maincolour == 'apricot'):
                    maincolour = 'fawn3'
                elif('honey' in maincolour):
                    maincolour = 'buff3'
                elif('ivory' in maincolour):
                    maincolour = 'beige3'
                
                if('apricot' in maincolour):
                    self.caramel = 'caramel'
            if rufousing != "silver":
                unders_colour = self.FindEumUnders(genes, banding, rufousing, self.unders_ruftype)
                if self.unders_ruftype == "rufoused":
                    unders_opacity = 45
                else:
                    unders_opacity = 25
        elif self.brindledbi:
            maincolour = "lightbasecolours0"
            colour = "white"
        
        return [maincolour, colour, unders_colour, unders_opacity]
    