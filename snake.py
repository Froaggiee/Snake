# -*- coding: utf-8 -*-
"""
Created on Fri Aug 29 12:13:24 2025

@author: cwendland2025
"""

class animalia1(): #kingdom animalia
    def __init__(self,name):
        self.animalia = name
        self.kingdom = "they are eukaryotic organisms, they do not have a cell wall, they're multicellular organisms that don't possess chlorophyll, and they often reproduce sexually"

    def animal_properties(self):
        print("The name of this taxonomy rank is:", self.animalia)
        print("The characteristics of this rank are:", self.kingdom)

class chlordata2(animalia1): #phylum chlordata
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.phylum = "they have a notocord, a dorsal hollow nerve cord, pharyngeal slits, and a post-anal tail"
    
    def animal_properties(self):
        animalia_instance.animal_properties()
        print("The name of this taxonomy rank is:", self.name)
        print("The characteristics of this rank are:", self.phylum)
    
class reptilia3(chlordata2): #class reptilia
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.Class = "They are cold blooded animals and rely on outside heat sources, they shed their skin and drop skin casts, they have internal ear openings rather than external, they have a monocondylic skull"

    def animal_properties(self):
        chlordada_instance.animal_properties()
        print("The name of this taxonomy rank is:", self.name)
        print("The characteristics of this rank are:", self.Class)

class squamata4(reptilia3): #order squamata
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.order =  "they have a flexible jaw structure (movable quadrate bones) and have scales or shields rather than shells or secondary palates"

    def animal_properties(self):
        reptilia_instance.animal_properties()
        print("The name of this taxonomy rank is", self.name)
        print("The characteristics of tis rank are:", self.order)

class pythonidae5(squamata4): #family pythonidae
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.family = "they have cats-eye pupils, little claw-like bits of bone, all pythons lay eggs, they have heat vision and see it through little pits on the scales of their lips, they use the heat sensors to locate food and prey animals"

    def animal_properties(self):
        squamata_instance.animal_properties()
        print("The name of this taxonomy rank is:", self.name)
        print("The characteristics of this rank are:", self.family)

class python6(pythonidae5): #genus python
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.genus = "they are constrictors rather than biters, they are nonvenomous, they are large in size and very powerful, they have a triangular head, sharp teeth which curve backwards, and prehensile tails, and they are bulky in size with the typical colors of brown, black, and tan"

    def animal_properties(self):
        pythonidae_instance.animal_properties()
        print("The name of this taxonomy rank is:", self.name)
        print("The characteristics of this rank are:", self.genus)

class morelia6(pythonidae5): #genus morelia
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.genus = "they constrict their prey rather than bite, they are nonvenomous, as adults they reach about 6.6-9.8 feet in length, they are typically arboreal to semiarboreal and spend most of their lives in the forest canopy, they are found in Indonesia, New Guinea, and throughout Australia"

    def animal_properties(self):
        pythonidae_instance.animal_properties()
        print("The name of this taxonomy rank is:", self.name)
        print("The characteristics of this rank are:", self.genus)

class malayopython6(pythonidae5): #genus malayopython
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.genus = "they are constricting snakes as opposed to biting, they are nonvenomous, it contains 2 species of reticulated pythons, it has different dorsal patterns and a dark mid-dorsal line from the rear to the front of the head, and red or orange (rather than brown) iris color, and they are very large snakes that are native to India and Southeast Asia"

    def animal_properties(self):
        pythonidae_instance.animal_properties()
        print("The name of this taxonomy rank is:", self.name)
        print("The characteristics of this rank are:", self.genus)

class Python_regius7(python6): #species ball python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Ball pythons are a near threatened snake, they are native to West and Central African grasslands, shrublands, and open forests, they are the smallest of the African pythons and grows to a maximum length of 72 inches, its name comes from their tendency to curl into a ball when stressed or frightened, they  are black, or albino and dark brown with light brown blotches on the back and sides, it is a stocky snake with a relatively small head and smooth scales, they are carnivorous snakes and eat birds and small mammals"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("            ,╓▄▄▄▄▄@W╥╥╖ \n ╓@▓▓▓▓██████████▓▓██▄,\n  @▓█████▓▓█▓█▓██▓██████▌▓▓╖ \n ╓▓▓▓▓██▓██▓███▓▓▓██▓█████▓▓█▌, \n ███████████▓▓██▓▓█████████▓▓█▓███▄▄▄ \n ]▓█▓▓▓▓█▓█████▓█▓▓█████▓██╟▓▓██▓▓▓▓▓████▄, \n ]▓▓████████████▒▀╢▓▓███▓██████▓█▌ ▀▓▓▓████▄ \n ▓█▓████████▓▓██,  ╙███████████▓█U   ╙█▓▓▓███▄ \n ,▄▄██▓▓▓▓▓▓@▓█████████▓╢▓▓╣▓█▄,▓▓████▌▓╣███▓█    ▓▓▓▓█▓██▓ \n g▓╢▓███████████▓▓▓███▓▓▓▓██▄▓▓▓███████▓█▌╣▓▓██▓▓▄╖ ╟▓▓▓████╣▓ \n █▓▓▓▓██████▓▓▓███▓▓▓▓▓████▓▓▓███████████▓██▒▓╣▓███████▓███████ \n ▓█▓▓▓████▓▓▓▓██▓█████▓▓▓▓████▓█████████▀███████▓▌╢╢▓▓████▓▓▓▓█▌\n  ▓██╫╣███▓██▓▓▓████████▓▓▓▓██████▓▓▓▓▓▓▓▓▓╢▓██▓▓███▄▓▓▓Ñ███╣▓▓▀ \n ╚███╫▓▓▓███▓▓▓█▓███▓███▓▓▓████▌█▓██▓▓▓▓█▓▓╬▓▓║▓▓▓█████████▓▓╜ \n ╙▓▓████▌╢╢▓▀██▓████████▓▓██▓█▓█▓▓▓▓▓▓██████▄▓█████████▀╜` \n ,╓╖╥▓█▓▓███▓▓▓▓▓▒█████▓██▓▓▓▓███▓▓▓▓▓▓▓▓▓█▓▓▓██▀▓▓╣╫▓▄ \n ,▄████▓▓██╣╣▓█▓▓▓████▓╣╢█████████████▀▓▓▓▓▓▓▓▓█▓▓██▓▓▓▓▓▓▓▓▌ \n ▓▓█▓████████▓╣██▀█▓▓▓██▓╣▓████▓╣╣▓██▓█  ╙▓▓██████████████████▌\n ▄██████▀▓▌▀`▀█▌╣╫█╗ ▓▓███▒▓█▓█▓▓▓▓▓▓███L    ▀█▓▓▓▓▓█▓▓▓██╢╢▓▓╫█ \n ╓▓██▀█▓▀▀▀     ╟█╢▓██▄▄▓██╢▓▒██▓█╣▓▓▓▓████▌     ╙▓██▓▓▓█▓▓██╣▓▓╣██[ \n ████▀╙          ▀█▓╣╣▒▓╣╣╣╢▓█▓█▓█████████▓▌      ▐███▓█████▌▓▓▓▒██▌ \n ▀███▓▓▓▓▓▓▀▓▓████▀███████▓, ,▄▄▓▓▓██▓▓███▒▓▓▓▒██Γ \n ```    ▐▓███▌▓▓▓▓▓▓█████▓▓▓▓██▓▓▓██████████▌\n ▓▓▓▓▓█▄▒▓▓▄████████████████████▀▓▓▓` \n └▓▓█▓▓▓███████▓▓▓▓▓▓▓▓╣███▓███▓▓▓▓`\n ╢▓▓█▓▓▓██████╢▓▓╣▒╢▄███████▓▓▓╜ \n '▀▓▓▓▓▓▓████▀▓▓▓▓▓▓▓▓▓▓▓▓▓▓╜ \n ╙▓▓▓▓▓▓▓▓▓▓▓▓▓██▓▓▓▓▓╜` \n '╙╙▓▓▓▓▓▓▓▓▓▀╨╜")

class Python_molurus7(python6): #species indian python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Indian pythons are a near threatened snake, they are native to most of India and their colors vary depending on the region they live in, they prefer to live in dry and arid places as opposed to swampy land, they typically grow to 9 ft and 10in and are often yellow or white with blotchy patterns that vary in tan to dark brown shades, they are carnivorous snakes and eat birds and small mammals"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print(" `▀███████▓█▓▓███▓▓▓▓████▓▓██████▓▒╙▒▒▒╣▓ \n `▀███████▓█▓█▓▓▓▓▓███▓▓███▓▓▓▒▓╣▓▓▓▓▄ \n ▀████████▓▓▓▓▓▓▓▓▓▓▓╫▓▓████▓▓▓▓▓▓▓ \n ▀█████████▓▓▓▓████▓▓▓████▓▓▓▓▓▓█ \n ▀█████████▓███████▓▓▓▓██▓▓▓▓▓█▌\n ▀█▓██████▓▓███████▓▓▓▓▓▓▓╝▓▓█▌ \n ,█████▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▄,               ▀██▓▓████▓▓▓▓█████▓▓▓▓▓▒▒▒▒▀▌ \n ▓████████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓@æ╖,      ▀█▓██▓█████▓▓▓▓▓▓▓██▓▓▓H╣▓▓▌ \n ▐██████▓▓████▓█▓▓▓▓▓▓▓▓▓▓█▓▓▓▓▓▓▓▓▓▓▓▓▄,  ╙███▓█████▓▓▓▓▓████▓▓▓▓▓▓▓█ \n ]████████████████▓▓▓▓╣▀▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█╖  ▀▓▓██▓▓▓▓▓▓▓▓▓████▓▓▒▓▓▓█ \n ╙▓████████▓▓▓███████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓███▄ ╙██▓▓█▓▓▓██▓▓████▓▓▓▓▓▓█ \n ▀▓████████████▓▓████▓▓▓▓▓▓╣▓▓▓▓▓▓█▓▓▓▓▓▓██,▓█▓▓▓▓███▓▓▓█▓█▓▒▒╢▒╜▓█ \n ▀▓▓▓▓██████▓▓▒█████▓▓▓▓▓▓▓▓▓▓████▓██▓█▓██▓▓▓▓▓▓▓▓▓▓▓███▓▓█▓▓▓▓▓ \n ╙▀▓▓▓████▓▓▓╢██████▓▓▓▓▓▓▓▓████████▓██████▓▓▓▓█████▓▓█▓▓████ \n ▀███▓▓▓▓▓████████▓▓▓▓▓▓▓▓▓▓█▓██████████▓▓▓▓▓█▓▓▓█▓█████ \n ▀▀████▓▀█████████▓██▓▓█▓▓███▓▓▓▓▓▓▓▓▓▓▓▓▓▓█████████▓ \n ▀███▓▓██████████████████████▓████▓█▓███▓████████ \n ╙▓▓▓▓▓██▓███▓█████████████████████████████████ \n ╙▀▓▓▓▓▓████▓▓█▓█▓██████████████████████████▓ \n `╙▀▓▓█████▓▓██▓████████████████████████'")

class Python_sebae7(python6): #species central african rock python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Central African rock pythons are a near threatened species, they are native to sub-Saharan African tropics, they often live near water sources and go dormant during dry seasons, they are the largest of the African pythons and the largest they grow is around 20 ft with the average length being around 9 ft 10 in to 11 ft 7 in, their body is thick and covered with colored blotches, often joining up in a broad, irregular stripe, their body markings vary between brown, olive, chestnut, and yellow, but fade to white on the underside, they have a triangular head with a dark brown spear shape on top, they are carnivorous snakes and eat birds and small mammals"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("                 ,,,╓╓,,╓╥╥╦æφ@▄▄▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▄▄▄φm╥╖,, \n ╓@╬╫▒╣▓▓▓▓▓▓▓▓▓▓▓▓▓██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▄p╖, \n ╥æ▓▓▓▓▒╢▓╬▓╣▒╢╣▒▓▓▓▓▓▓▓▓▓▓▓▓╢▓▓▓▓▓▓▓▓▓▓██▓▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓@╖ \n ▓▓▓▓▓▓▓╣╫╢▓██▓▓▓▒▒╬╫▓███▓▓▓▓▓▓▓▓▓▓▓╣▒╣╣▒▓▓▓▓▓▓████▓██▓▓▓▓▓▓▓▓▓▓▓▓▓▓╣H \n ███████▓▓▓▓▓▓█▓▓▓▓▓▓▓▓▓▓██▓▓▓▓█▓╣▓╢╣╣╢╢╣╣╫██████▓▓▓▓▓▓▓▓▓█▓▓▓▓▓▓╢▓▓▓╣▒╣,\n █████▓▓▌▓▓▓▓██████████▓▓▓▓▓▓▓▓▓▓▓▓▓╣╣╢▒▒╣╫╣▓██████▓███▓▓▓▓▓▓▓▓▓╢╣╣▓╣╣▒╢▒╗ \n ███▓████▄╝▓╣▓▓▓▓▓▓▓█████████▓▓▓▓▓▓▓▓▓▒▓▓▓▓▓▒▒▒▒▀▀█▓▓▓▓▓▓██╣╬▓╣╣╣╢╢╢▒╣▒▒╣▓╣ \n ██▓██▓████▓Ñ╣▒▓▓▓▓▓▓▓▓██▓▓█▓▓▓▓▓▓▓▓▓▓▓▓╣▓▓▓▓▓██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╢▓▒ \n █▓█▓▓█▓██▓█▓██▓▓▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓╣╢╣▓╢╣▓▓▓▒▒██▓▓▓█████▓█▓▓█████████▓▓▓▓▓▓▓▓▓▒ \n ▓▓█▓▓▓▓▓▓█▓▓▓█▓▓▓▓▓▓▓Ñ╝╣▒▒▒▒▓▓╫▓▒▒╫▓▓▓▓▓▓╣╢███████████████████▓▓▓▓▓▓▓▓▓▓▓╣▒ \n ▓▓▓▓▓▓▓▓▓▓▓▓▓▀▀▀          '╙▒▒▓▒╢▓██▓▓▓█▓▓╣╨██▓██▓██████▓█▓▓▓███▓▓▓▓▓▓▓▓╣╢▒ \n ▓▓▓▀▀▀'                       ▓▒▓▓██████▓▓▓▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╣╣▒ \n ▓▓▓▓████████▓Ñ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒╢▒` \n ▀▓▌▓▓▓█▓███▓▓█▓╜╙╩╝╫▓▒▓▒▓▓▓▓▀▓▓▒▓▓▒▓▓▒╫▒╝` \n ▓██▓▓███▓▓██▓          `╙╙╩╝╝╝╝╨╩╝╜╙` \n ▓▓█▓▓██▓▒██▓▌ \n j▓▓██████▓▓▓ \n ╟▓██████▓▓ \n ╙╩▓▓▓▓▓▀")

class Python_bivittatus7(python6): #species burmese python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Burmese pythons are a vulnerable species, they are native to a large area of southeast Asia but is an invasive species in Florida, living in marshes, grasslands and swamps, the maximum length for a Burmese python is 19ft but on average in the wild they are only around 16 ft long with the women often being longer than the men, they are a dark colored snake with brown blotches that are bordered with black down their back, they are carnivorous snakes and eat birds and small mammals"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("       ,╓╖m╗@Φ╖H╓@╗╖, \n %Ñ▒╣▒▒▒▒▒▒▒,@╥╖           ,╖H▒╢▒▒▒▒▒▒▒▒▒▒╠▒▒▒▒▒╗ \n ╓╥╣▒▒▒▒▒▒▒▒╣▒▒╣╣▒▒╣▒▒▒▒╢H╖     ╥╢▒╢╢▒▒▒╢╣╢▒▒╢▒▒╢▒▒@▒▒╟▒▒ \n ╥╢╢▒▒╢▒╢╢╢▒╣╢╢╣▒▓╣╣▒╢╫▒▒▒▒▒▒╢╢   ▒▒▒▒▒▒▒╢▒▒▒▒▒▒╢▒▒╢╢╢╢▒▒▒▒▒ \n ╖▒▒▒╢╫▒▒▒╣╢╫╢╣╬▓▓╬▓▓▓▓▓▒▒▒▒╣▒▒▒▒▒,╣╣▒▒▒▒▒▒╢╫▒▒▒▒▒▒╣╨╜║▒╬╣╫╢╢╜ \n ╥▒▒╢╢╣╢╣▒▒╫╫╣▒▒▒▒▒▒▒▒▒▒▓╣╢╣▒▒▒▒▒▒╣▒╢▓▓▒▒▒▒║▒▒▒▒▒▒▒▒▒▒▒▒▒▒░▒▒▒, \n ,╖╢@▒╢╢╢╣╟╫▓▓▒▒▒╢▒╢▒╢╣▒▒▒▒╢╢▓▒]▒▒▒▒▒╢╣▒╫▓▓╣▒▒▒▒╢▒▒▒║▒▒▒▒▒▒▒▒▒▒╢▒▒╖ \n ╓▒▒▒╢╫▒╣╣╢╢▓▓▓▒▒▒▒▒▒╫▓▓▓▓▒▒▒╢╫▒▒▒▒▒▒▒▒▒▒▒║▓▓▓▒╣╣▒▒▒▒▒▒▒▒▓╢╣╣▒▀▓▓╫Ñ▒▒╢╢ \n ,╣▒╢▒╢▒▒╢▒╫▓╫▓▓▒▒▒▒▒▒╢╫▓▀║▒▒╢╢╢▓▓▒░▒▒▒▒▒▒╝▒▒▀█▓▓▓╣╣▒▒▒▒▒▒▒▒╙▀▀▓▓╬╣▒▒╫╢▒` \n ,▒▒▒▒▒▒▒▒╣╫▓▓▀,]▒╣╢▒▒▒▒▓╓▒▒╫▒╢▒╣▓╣╢▒▒▒▒▒▒╣▒▒▒╣▒▒▒▒▒▒▒▒▒▒▒▒▒Ñ╢ \n ║▒▒▒╣╢╢╫▒║▒╣╣╢╫▒▒▒▒▒╢╢╢▒▒╣▒╢╢╢▓▀ ▐╣╢╢▒╣▒╫▒╢╢▒╣╢╢╢╣╫▓▒╢▒▒▒▒▒▒▒ \n ╣╢▒▒╢▒▒╢▒▒╫╬╣╣▒▒▒▒▒▓▓▒▒▒▒╢╣▓▀    ▓▒▓▓Ñ▒╢╢▒▒╣╢▒╢╢╢▒╢▒╣╜▒╢▒╣╣▒ \n ╚▓▒╢╣▒▒▒╢╢▒▒╫╬▓╢╬▓▒╣╫║╣╫▓╜       '▓╢╢╢▒╢▒╣▓▓▓▒╣╣▒╣▒▒╢╣╢▒╣╣ \n ß╣╢╣╢║▒▒▒▒╨╬╬▓▓╩▓▀▓▓▒▒▒▒▒▒▒╩             ╙▓▒╢▒╢╣╢▒╢╢▒╣╢╢▓▒╢╣▓' \n '╨╬╢╢▓▓▒╢╢╢▒▓▒╣╢╢Ñ╜`                    `'╙╙╜╜╜╙╙'` \n  ```````")

class Python_natalensis7(python6): #species southern african rock python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Southern African rock pythons are a least concern species which means there is no threat to their life, they are native to Southern Africa in the savanna and woodlands, the largest Southern python recorded was 19ft long but they grow to an average of 9ft 2in to 13ft 1in with the females being significantly larger than the males, it has similar colorings to a Central African rock python but has a dark patch that more resembles a stripe than a patch, they are carnivorous snakes and eat birds and small mammals"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print(" ,▄▄▄▄▌          ,,,,,,╓╓╥╓,,, \n ▓▓▓, ,,╥▄▄▓▓▓▓▓▓▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓╣▓Nw \n ╙█▓▓▓▓▓█▓▓▓▓████▓█▓█▓█▓▓██████▓▓▓▓▓▓▓ \n `,,╓╗@@@▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╣▓▓▓▓▓▌ \n ╓@╢▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█▓███▓▓▌ \n ╔▓▒▓▓▓╣▓▓▓▓▓▓██▓▓▓▓██▓▓▓▓▓▓██▓▓▓█▓█▀ \n ╔▓▓▓▓▓▓▓▓▓▓▓▓█▓▓█▓▓▓▓██▓▓▓████████▀,▄╖p@@@▓▓▓▓@▓ß0æ╦╥╖, \n ▓▓╣▓╢▓▓▓▓▓▓▓▓▓██████▀▀▀▀▀▀▀▀▀▀▀,▄B▓▓▓▓▓▓▓▓╢▓▓▓╣▓▓▓▓▓▓╫▓▓▓▓▓N╖ \n ▐▓█▓▓▓▓▓▓▓▓▓▓▓▌,,,,,, ,,,╓▄▄▄$▓▓▓▓▓▓▓▓▓▓▓▓▓█▓▓▓▓▓▓▓▓▓╢▓▓▓▓▓▓▓▓▓▓╦ \n ▐██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▀╫╫╫▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██████▓▓▓▓▓▓▓█▓▓╣▓▓▓▓╣╗ \n ████▓▓▓▓╣▓▓╫╣▓▓▓▓▓▓▓▓▒▒▓▓▓▓▓▓g█▓█▓▓█▓▓▓▓█▓▓█▓▓▓█▓▓█▓▓███▓▓▓▓▓▓▒╫▓▓▓ \n ╚▓▓█▓▓▓█▓▓▓▓█▓▓█▀▓▓▓▒▓▒██████▌▓▓▓▓▓▓█▓▓▓█▓▀▀▀▀▀▀▀▀▀▀███▓▓▓▓▓▓▓▓╬╫▓▓ \n ▓▓▓██▓▓██▓██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓███▓▓▓g▄&@&▄g╗╦φg@@╢▓▓▓▓╢╢╣▓▓▓▓▓▓ \n ▀███▓▓▓▓█████▓█▓█▓▓██▓▓▓█▓▓▓▓▓▓▓╣╢╨╣╣▓▓▓▓▓▓╬╫▓▓▓╫▓▓▓▓▓▓▓▓▓▓█▓▓▓ \n ▀▀▀███████████▓▓████▓╣▓▓▓▓▌▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╫▓▓▓███▓▓▓▓▓▓▌ \n ▄▓▓▓╣▓▓█▓██▀▀▓▓▓██▓▓▓▓▓█▓▓▓▓▓▓▓█▓▓▓▓▓█` \n █▓▓▒╢▓▓▓▓▓▓▓▓▓██▓█▓███████▓█▓▓███▓▓▀' \n ]█▌▓▓▓▓▓▓▓▓▓█▀▀▀▀▀▀▀▀▀▀▀▓▓█▀▀▀▀▀▀,,,, \n █▓▓▓▓▓▓▓▓▓▓▄╥,           ,,g▄▓▓▓▓▓▓╢▓▒▓▄╖ \n ▀▓▓███▓▓▓▓▓▓▓▓▓▓▓@@▓▓▓▓╬╣╣▓▓▓▓█▓╬█▌▓▓█▄▓▓▓▓ \n ▀██▓▓▓▓███╠▓╣▓▓▓▌▓▓▓▓▓╢╣▓▓▓▓███▓▓▓▓▓▓▓▓▓▓▓▓▄ \n '▀▓▓▓▓█▓▓▓▓██▓▓▓Z▓▓█▓█▓▓▓▓▓▓▓▓▀ ▓▓▓▓▓▓▓▓▓▓▓▓ \n ▀▀██▓▓█▓▓▓█▓██▓▓▓▓▓█▓▀▀    ▓█▓▓▓▓▓▓▓▓▓▓▌ \n `▀▀▀▀▀▀▀▀▀'         '▓█▌▓▓▓▓▓▌▓▓ \n ▌█▓▓▓▓▓▓▌' \n ▓██▓▓▓█▌ \n ▀████▀  ")

class Python_curtus7(python6): #species sumatran short-tailed python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Sumatran short-tailed pythons are a least concern species, they are native to Sumatra and lives in wet places such as rainforests and swamps, they grow to the average length of 4.9-5.9ft with a heavy build and a short tail relative to their overall length, their color pattern consists of a beige, tan, or grayish-brown ground color overlaid with blotches that are brick- to blood-red in color, they are carnivorous snakes and feed on a variety of mammals and birds"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("                        ,▄▄████████████████████████████████████▄▄▄, \n ,▄██████████████████████████████████████████████▓█▄▄ \n ,▄███████████████████████████████████████▓▓▓▓▓███████▓███▄ \n ▄████████████████████████████████████████████████▓▓▓█████████▄ \n ,██████████████████████▓████▓▓████▓█▓▓███████████████████████████ \n ▄█████████████████▓████▀▀▀▀▀''''▀''```''▀'╙▀▀▀▓█▓██████████████████ \n ▐█████████████████▀╙                ▄▄███████▄▄,   `▀▓██████████████r \n ╒████████████████╜                ,██▓▓█▓████████████████████████████ \n ▓██████████████▌                  ███▓███████████████████████████████ \n ▓██████████████                  ▐███████▀█████████████████████████▓ \n ▓██████████████                   ▀██████▄  `▀▓██████████████████▓▀ \n ▓██████████████▌                    ▀████▓██     ▀▀▓▓▓██████▓▓▓▀▀ \n ▐███████████████▌                     ╙██████            ` \n ▓████████████████▄                    ▐█████, \n ███████████████████▄▄,               ▐██████▄ \n ╙██████████████████████████████▄▄▄▄▄▄,╙▀█████▌ \n ▀██████████████████████████████████████████▄▄, \n '▓████████████████████████████████████████████████████▄▄▄▄▄▄ \n ▀████████████████████████████████████████▀▀▀▀▀▀▀▀▀▀▀```- \n ▀▀▓▓█████████████████████████▓▀▀`")

class Python_breitensteini7(python6): #species borneo python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Borneo pythons are a least concern species, they are an endemic species to the island of Borneo and are also found in Indonesia and Malaysia, they live in areas that have lower elevations on poorly drained flood plains or on the edges of swampy areas, they have an average length of about 4 ft but they have been reported to reach 7 ft with the females being larger than the males, their color pattern is usually tan with brown blotching, which varies greatly, hough no instances of albinism have been reported, a few individuals display a significantly lighter color, appearing more yellow than brown, they are carnivorous snakes and feed on a variety of mammals and birds"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("                               ,▄p▄███▄██▄███▄╖, \n ╓g██▓▓▓▓▓▓▓▓▓▓██▓▓▓▓▓██▌╖, \n ▄▄█▓▓▓█▓▓▓▓▓▓▓▓█▓▓▓▓▓▓╣██▌█▓██▌╖ \n ▄███▓▓▓╫▓▓▓▓▓▓▓▓╣▓▓▀╨▀▀▀╙▀╩▓█╣██╢███▄ \n g▓███▓▓▓█▓▓▓╫▓▓▓▀`             '▀▓▓▓█▓██╥ \n ▄███▓▓▓█▓╣╫▓╟▓╜                     `▀▓█▓███▄ \n ,▓▄██▓▓▓▓╢╢╣╢╜                           ▀▓█▓██╫, \n ╒▓███▓▓█▓▓▓▓╜                               ╙▓▓▓██▓, \n ,▓██▓▓▓█▓▓╫╬                ,  ,╖              '▀████▓Nµ \n ▓███▓▓▓▓╣╢╢      ▄▄▄▄,╦▓▓▓╣▓▓▓▓▓▓█                ╙▓▓████▓▄▄,,       ,▄⌐ \n ]▓███▓▓█▌╢▓▌   ▄███████▓▓▓▓▓▓▓▓█▀▀                     ╙▀▀▀▀▀▀▀█╣▀▀▀▀▀ \n ╟▓█▓█▓▓█▓▓╣▌   █████████▓▓▓██▀ \n ╟▓████▓▓▓▓▓╫   ███████▄▄, \n ]▓▓███▓▓▓█▓╣▓   ▀██▓████▓█▄ \n ▓▓████▓▓█▒█▓▓,    ▀██╢████L \n ╘▓▓█▄████▓▓███▓,    █▓████▓ \n ╙▓▓███████▓▓▓▓██▓████████▌ \n ▓████▓██████████▓█▓███▓ \n ╙▓▓██████▓████████▓█▓ \n ▀█▓▓█▓█████████▀`")

class Python_brongersmai7(python6): #species blood python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Blood pythons are a least concern species, they are native to Southeast Asian tropical swamps and marshes, the male snakes are an average of 36-60 in and the female snakes are an average of 48-72 in, their color pattern consists of rich, bright red to orange to a duller rusty red ground color, although populations with yellow and brown are known; this is overlaid with yellow and tan blotches and stripes that run the length of the body, as well as tan and black spots that extend up the flanks, they are carnivorous snakes and feed on a variety of mammals and birds"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("             ▓▓╢▓▓▓▓▓▓▓▄▒▒▒▀▓▓▓▓@╖,                    ▓▓▒▓╣╣╢╢╢╢╣╢╢▓▓░░▒▄ \n ▓▓▓▒▒▓▓▓▓▓▓▓▓▄▒▒▒▒▓▓▓▓╣%╖,                ╙▓▓▓▒░░╢╢╢╣╢╢╢▒▒▒▓▄ \n ▓▓▓▓▓╣▓▓▓▓▓▓▓▓▓█▓▓▓▒▒░▀▓▓▓▓▄╖              ╙▓█▌▓╣▒╢╢╢╢▒░▒▒▒▓▄ \n `▀▓▓▓██▄▒╣▒▓▓▓▓▓▓▓██▓▓▓▓▓▒▒░╠▓@╦,           ▀▓▒▒╠╣▒▒╣╣▓▓░▒▒▓⌐ \n `▀▓▓▓▓▓█▓▓▓▓╢╣▓▓▓▓▓▓▓█▓▓▓▓▓▓▒▒║@╖         ▓▌▒▓╢▒▒╢╢╢▓░▒▒▒▓ \n ╙▓▓▓▓▓▓▓▓█████╣╣╣▓▓▓▓▓▓▓▒▒▓▓▒╢N        █▒╢╢▒▒╢╢╢╢▓░▒╢╫L \n ╙▀▓▓▓▓▓▓▓█▌╢████▒▒▒▓▓▓▓▓▓░▒╢W      ▓▒▒▒,░║╢╢╢▓▒▒▒█▓ \n '▀▓▓▓█▓▓█▓█▓▓▒▓▓╣▓▓▒▒╠▓     ▐█░▒╓╢▒▒╢╢▓░▒╢▓▓ \n ,,'▀▀█▓▓█▒▒▓╢▓▓W▒▓▌    ▐▒╣╢▒▒▒▒╢╢░░▒█▌▓L \n ╔▓▓╣╢╜╫▓▓╦,███▌▒╣▓╣╣╢▓▓    ▐▓░║▒▒▒▒╢▓░░▒╢▒▓▌ \n ╫╫▓▓█▓▓▓▒╜╣╢▒▒▀╢╢▓▓╣╢▓▓▓     ▀ª▒▒▒▒╢Ñ░░▒╢╫█▓▌ \n j╫╬▓▓▓██╫╣▓╣╢╜▓▓▓▓░g▓▓▓█▌     ▌]▒▒▒╢╢╣░▒▒╢▓█▓L \n ▓╣▓▓╣▓▓▓▀▓▓▓▓▓▓▓▓▓▓█▓▀`     ]▒╣▒▒▒╣╣╢▓▒▒╢╢▓▓ \n ▓╣▓▓▓▓▓▓▌  ╙▓▓▓▓▓▀▀`        ▐▌▒░║▒╢╢╫▓▒╢╢╫▓▌ \n ▓▓▓▓▓▓▓▓▌                   ▀╓╣╣▒▒╢╢╢▓▒╢╣▓█ \n ▀▓▓▓▓▓▓U                  ▐▒╙╣▒▒╢╢╢╬▓▓▓▓▓▌ \n ▀█▓▓██U                  ▒▒╥╣▒╢▓░░░▒▒██▓ \n █████U                 ]╢╣▒▒╣╫░░░▒▒▒██▌ \n ▀▀▀`                  ¿░░▓╢╫▓░░▒▒▒███ \n ╔╣╣▒╢╢╢▒░░▒╢╢███`")

class Morelia_kinghorni7(morelia6): #species australian scrub python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Australian scrub pythons are a least concern species, they are native to forests in Northern Australia and are not to be confused with the Amethystine python, they have an average size of 8.8ft - 9.5ft with the males typically being larger than the females, they have an ornate back pattern consisting of browns and tans, with many different natural variations. Its belly is usually white, sometimes with some yellows, they are carnivorous snakes and eat small mammals and birds"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("                                          ,▄▄▄████▓████▄▄▄, \n ▄███████▓█▓▓▓▓▓▓▓▓██▄ \n ,▄▄▄▄▄▄▄▄            ▄█████▀▀        `▀▀▀▓▓▓█ \n ▄▓▀▀-     ▀▀▌         ▐███▀               ,▓▓▓█ \n ▄█▀           ▐⌐        ███▌            ,▄▄██▓▓█ \n █▌            ╜         ███        ,▄▄▓▓▓█▓▓▓█▀ \n ▀█▄                    ╓███▄▄▄▄▓▓▓▓▓▓▓▓▓▓▓▓▀▀ \n '▀██▄▄▄,        ,▄▄▓█▓▓▓▓▓▓▓▓▓▓▓▒▓▓▓▓█▀▀` \n '▀▀▀▓▓&▄▓╣▓▓▓▓▓▓▓▓╫▓▓▓▓▓▓▓▓▀▀` \n ,╣▓▓▓▓▓▓▒▓▓▓╬▓▓▓▓▓▀'       ,,,,,,,, \n ▄▓▓▓▓▓▓▓▓▒▓Ñ╜╢▓▓▓▓▓▓▓╦▄▓█████▓█▓▓▓▓▓▓▓▓▓▓╗, \n ▄▓▓▓▓▓▒▓▓╣▓`    █▄╜╨▒▓╢▓▓▓█▀▀▌▓▓▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▄ \n ▄▓▓▓▓▓╢▓▓╜        ▀██▄░╙▒▒▒▓▓▓▓▒▒▒▒▒▒▒▒▒▒▒▒▓╫▓▓▓▓▓╗ \n ▐▓▓▓▓▓▓▓▓          ███████▄░░▒▒▓▓▓▓▓@▄╖,  '╨╫▒▒▓▒▓▓▓▓, \n ▓▓▓▓▓▓▓▓           ███▓██▓`   '╨╜Ñ╨╢▒▓▓▓▓█▓▄µ ╙╣╫▓▓▓▓▓▄ \n ▓▓▓▓▓▓▓▓           █████▓`            '╜▒▒▓▓██▄ ╙▒▓▓▓▓▓▓ \n ▓▓▓▓▓▓╬▓          ▐███▓█▓                 ╙▓███▌  ╣▓▓▓▓▓▓ \n ╙▓▓▓▓▓▓▓▓,     ,▄▓███▀█▓▌                  ▐███▌   ╙▓▓▓▓▓▓ \n ╙▓▓▓▓▓╢▓▓▓╬▓▒▓▓▓█▓█▓▓▓▌                   ▐▓▓█▓█▄  ▐▓▓▓▓▓▌ \n ▓▓▓▓▓▓▒▓▓▓▓▓╣▓▓▀▓▓▓╝                     ▓▓▀Ñ▓▓▓▓╬▓▓▓▓▓ \n ▀▓▓▓▓▓▓▒▓▓▓╦▓╫▀╜                         ╝╣%▒║▓▒▓▓▓▀ \n `▀╙╩╩▀╜""                                '╙╝╜╙'")

class Morelia_spilota7(morelia6): #species carpet python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Carpet pythons are a least concern species, they are native to Australia, new Guinea, and the Northern solomon islands, they grow to an average size of 6.6-13.1 ft with the females often being larger than the males, their color varies ranging from olive to black with white or cream and gold markings, the patterning may be roughly diamond-shaped or have intricate markings made up of light and dark bands on a background of gray or a version of brown, they are carnivorous and eat small mammals, birds, and lizards"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("            ,▄▄▄███████████████▄▄▄▄,, \n ▄█████▓▓╢██╢╢╢██╢╢╣▓╢▓█▓██▓██▓▓▓▄▄▄, \n ▓▓█▓██▓▓████▓██▓▓█▓▓▓▓██▓╢╣▒▓███▓▓▓█▓██▓▓▄▄▄▄▄▄,, \n ▓▓█▓▓█▓▓▓▓▓▓▓▓█▓██▓╢▓███▓▓████╢▒▒╣█▓█╣▓▓█▓███▓██████▄▄, \n ██████▓██▌▒▒▀█▓▓▓██▓▓▒▒▓█▓██▓▓▒▒▒█▓▓▄▓▒▒██╣╢╢▓██▓▓▓██▓█▄ \n ▄██▓█▓▓█▓╢ ▄███▒▓█▓▓▓▓██▓▓▓██▓▓██▓▓▓▒▒▒▒║▓█▀▒▓██▒╢▓████▓▓▓▄ \n ▓▓█▓▓▓▓╢╜ ▐▓▓████▌▒▀▀█▌╢╢╢▓▓█████████▓▓▓▀▓▓▒▒▓▓▒▒▓█▒╫████▓▓▌ \n █▓▓▓▓▓`   █▓▓▓▓▓█████▓▓▒▓▓▓█████▓▓▓███▓██  ▄▄██▓▓▒▓█▌▒▓██▓▓▓▄, \n ╙╨╨╜`     ▓▓██▓▓▓█▓▓▓▄`  '▀▓█▓╫█▓█▓█▓▓▓▓█▌█████▓█▓█╢▓▓████▓▓██▓█▄, \n ╘▓▓▓██▓▓▓████▄      ╙▓▓██▓▓▓███▓█▓▓██▓█▓▓▓█▓╢╣╣▓▓▓█▓██▓▓▓ \n ╙╣▓█▓█▓▓▓▓▓███▓▄    ▓▓█▓▓▓▓██████▓███▓▓▓▓█╣╢███▓▓▓▓▓█▓▓▓█ \n ╟▓▓▓▓███▓▓▓████▓▓▓▓██▓▓▓█▓▓▓██▓▓▓█▓█▓╣▓▓▓██▓█▓▓▓████▓▓▓█ \n ╣╬╫█▓▓▓▓╢▓▓▓▓▓███▓▓▓▓███▓▓█▓▓██▓▓█]▓█▒▒╢╣██▓▓█▌▓▓█▓▓▓█▌ \n ╚▓╣╢╢█▓██▓▓╣▓██▓▓╣▓▓▓▓▓█▓▓▓█▓▓██▓█▓██████▓▓▓█████▓▓█▓ \n ╙▓╣▒██▓╣▓╣▓█▓▓▓╢╢╣╣╢╫╢▓▓▓▓▓██▓▓█▓▓▓▓████▓▓▓▓▓▓▓▓▓█▓L \n ╙▓▓╢╣╢╫▓█▓▓▓███▓╢║╣▓╫╢▓▓▓▓██▓▓▓██▓▓▓▓▓█▓▓█▓▓▓██▓Γ \n ╙╨╢▒▓██▌▒▒▒▒▒▀▀▓██▓███▓▓▓▓▓▓▓▓▓▓▓██▓██▓▓▓█▓▓▓ \n ▓▓▓▀▀▓▄▒▓▓╢╫╬██▓▓██▓▓▓▓████████▓▓▓▓▓██▓▓▓ \n ]▓▓██▓▓▓▓▓▓█▓███▓▓▓▓▓▓█████▓▓▓▓▓▓▓█▌▓▓▓▓")

class Morelia_viridis7(morelia6): #species green tree python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Green tree pythons are a least concern species, they are native to New Guinea, some islands in Indonesia, and the Cape York Peninsula in Australia, their max length is 6.6ft with the females often being slightly larger and heavier than the males, these snakes are most well known for their vibrant green skin with small white spots, the juvenile snakes are a bright yellow with black spots, they are carnivorous snakes that eat small mammals and sometimes reptiles"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("                                                      ,,, \n ,,,,,,                      ░▒ ║▒╖╓╓,, \n ,╖╖▒▒╫@▒╫▓▓╬╣▒╫▓╖                 ╓╫▓▓▓▓▓▓▓▓▓╣╣╖ \n ╓▒▒▒▒╣╢╬╢╣╢╣╢╢╣╢▒╣▒╠▓@             ,╫╣▓▓▓▓▓▓▓▓▓▓▓╢▓▓╗ \n ╓▒╢▒▒▒▒▒╫╢╢▒╣╢╢╢╣▒▒▒╢╢▒▓▓▓m,         ╓╢▒▓▓▓▓▓▀▀╙╙╨▒▒▒╢╢╣@ \n ╓╢▒▒▒▓▒╫╣╣╢╢╢▓▓▓╢▓╩╨╜╢▒╢╣╟▓▓▓▓▓@╖╖╖╓╓p╢╢╢╣▓▓▓`       ░▒╢▓▓▓ \n ╓▒▒▒╢▓▓▓║╣╢╢╣╢▓▓▓▓`     ▒╢╢▓▓▓[   `''']▒╢╫╣▒▓█        ╓▓▓▓▓▓╜ \n ▒▒▒╢╫╫▓║▒╢╣╢▒╢▓▓▓C      ▒▒╫▓▓▓[     ╓@╣╫╬▒▓▓▓       ╖╢▒▓▓▓▀ \n ░▒▒▒▒▒╢▌║╢╢╣╢▒╢▓▓▓U      ]╢╫▓╢▓▓▓@╣╢╢╣▒▓╣▓▓█▓,,,    ║╢╢▓▓▀      ,╓╖╖╖, \n ]╢▒▒▒▒╟╣▒╨╣╢╢▒╢╫╣╫@       ╢╢▓▓▓▓▓▓▓╣▓╣▓▓▒▒▒╣╣╬▓╬▒▓▓φ▓▓▓▓▓    ,q▓╣▓▓▓▓▓▓▓, \n ▒╨▒▒▒▒╫╢▒╣╣╢▒▒▒╢╢╬╖       `╨▓▓╣▒▓▓▓▓▀▒▒╙╬╣▓▓▓▓▓▓▓▓▓╣▓▓▓▓▓▓▓▓▓▓▓▓▓▀╢╢╢▓▓▓ \n ░▒▒▒▒╢▒▒╢╢╣╣╣▒╢▒▒╣╣╖      ,,▒▒▓▒▒▒▒▒╢╣▒@█▓▓▓▓╫▓▓╣╢▒▒▓▀▓▓▓▓▓▓▓▀  ╥▓▓▓▓▓▓ \n `╙▒▒╢▒╢@▒▒╢▒╢▒▒▒▒╢▒▒▒▒▒▒▒▒▒▒╢╣▒╢╣╢╣▒▓▓▓▓▓▀▀▒▒▒▒╢╢╢╢╝[        ╥╢▓▓▓▓▀` \n ▒▒▒╠╫╣╣▒╫▒▒▒╣▒▒▒▒▒▒▒▒▒╢╢╢╢╢╢▒▒▒▓▓▓▀▀`    ▒▒▒▒▒▒╢▒▒▌       ╟▓▓▓▓▓▓┐ \n '▒▒╢╢╫▓╖╙╣╜▒╫╣▒╢╣▒▒╢╢╢╣▒╢▓▓▓▓▓▀▀        ╢▒▒▒▒▒▒╢╣╢C       ╢▓▓▓▓▓▓▓ \n ]▒╢╢╣▓╣@ '╜▒▒╢╢╢▒▄▓╫▓▓▀▓║▄╥╥╥╖╖╖,,,╓m╣▒▒╢▒▒▒╢╢╣▒╩        '╢▓▓▓▓▓▓Ç \n ╢╢╢╢╣╢╢▒╫H╖╓,,║▄╬╣╣▓▓▒▒▒▒▒▒▒▒▒▒▒▒╣╢╬╢╣╣╢╢╢▒╢▓╢'           ╙▓▓▓▓▓[ \n ░╢╢╢╢╢╢▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒╢╢▒╢╣╣╣╢╣╣╣╣╣╣▓╣@╜               ╫▓▓▓▌ \n ╙╢╣▒╢╣╣╣▒▒▒▒▒▒▒▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓╬╬▓▓▓╥╬╬╝╜`                   ╙╜╙ \n ╙▒▒▒╣╢╣╢▒▒▒▒╢▒╫▓╜╙`")

class Malayopython_timoriensis7(malayopython6): #species timor python
    def __init__(self, name):
        super().__init__(name)
        self.species = "Timor pythons are a vulnerable species, they are a dwarf species native to Southeast Asia, they are fairly long, over 7 feet long but are relatively thin pythons, they are green-brown with a dark brown pattern from their head to mid-body, the lower half of their body is completely brown, and their skin can have an iridescent appearance, they are carnivorous and eat birds and small mammals"

    def animal_properties(self):
        super().animal_properties()
        print("The name of this species is:", self.name)
        print("The characteristics of this species are:", self.species)
        print("                                 ,▄▄&▓█▓▓▓▓▓▓▓▓▓▓▓@ \n ,▄▄██▓███▓█▓▓▓▓▓▓▒▓▓▓▓▓▓▌ \n ,▄▄█████▓▓▓▒▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓█▓ \n ,▄██████▀█▓█▓▓██▓██▓▓▓████▓▓█▓▓▓▓██▓▓█▓▓▓██▄▄▄▄, \n ,█▓███▓▓███████████▓▓█▓█▓██████▓▓██▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█▓▓▄, \n ,██▓▓████████████████▓██▓▓█████▓████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▄, \n ,██▓██▓▓▓▓████████▓▓▓▓█▀▓▓██████████▓▓▓▄,    ''▀▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╕ \n ▓███▓████████████▓▓▓██▓▓▓▓██████████▓█▓▓▓▓▓█▓▄       ╙▓▓▓▓▓▓▓▓▓▓▓╗ \n ,███▓████▓▓███████▌▓█▓▓▓▓▓▓`███▓███╨╜▒▒▓▓▓▓▓▓█▓█▓▓▄       ▓▓╢▓▓▓▓▓▓▓╕ \n ▓▓███▓▓▓▓█████████▓▓▓▓▓▓▓▓,▄█▓▓████L   '╢▓▓▓▓▓▓▓██▓█▄     ]╢▓╣▓▓▓▓▓╣╣ \n █▓██▓▓█████████████▓▓▓▓▓▓▓███▓▓████       ╙╜╩╜╬▓▓▓▓█▓▓   ,▓╬▓▓▓▓▓▓▓▓╣ \n ▐▓▓████▓█▓▓██████████████████████▀              `╙╜╜'   ╔▓╣▓╣▓▓▓▓╣▓╣╢ \n ▓█▓███▓████▓██████████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▄▄,           ╓╬╣╣▓▓▓▓▓▓▓▓▓╣` \n ▐███████▓█▓▓▓█████████▄ ' `` '▀▓▓▓▓▓▓▓▓▓▓▓▓▓▓,      ,▓╢▓╣▓▓▓▓▓▓▓▓╣╢┘ \n ▀▓█▓▓▓███▓███▓█████████▄        `╙╝▓▓▓▓▓▓▓▓▓    ╓╬▓╣▓▓▓▓▓▓▓▓▓▓╢▓ \n ╚▓████▓██▓▓▓▓▓▓█████▓█▓██▄▄,,     ,╟▓▓▓▓▓▓▓▌ ╥▓▓▓▓▓▓▓╣▓╢▓▓▓╫╣╝ \n ╙▓▓▓█▓▓██▓▓▓▓██▓▓▓█████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓╣▓▓▓▓╢▓╣▓▓▓▓▓╣▓ \n ▓▓▓▓█▓▓█████▓▓▓▓▓▓▓▓▓▓▓▓▓▀▓▓▓▓▓▓▓▓▓▓╢▓▓▓╢▓▓▓▓▓╢▓▓▓▓▓╢╣╣╜ \n ╙▓▓█▓▓██▓▓▓██████▓▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██▓╢╢╣╬▓▓▓▓▓▓▓╣╢╝ \n ╙▓▓▓███▓▓████▓▓▓▓▓▓▓▓▓██▓▓▓▓▓▓▓▓▓▓▓███▓▓▓▓▓▓▓╣▓▓╝")

animalia_instance = animalia1("kingdom: animalia")
chlordada_instance = chlordata2("Phylum: chlordata")
reptilia_instance = reptilia3("Class: reptilia")
squamata_instance = squamata4("Order: squamata")
pythonidae_instance = pythonidae5("Family: pythonidae")
python_instance = python6("Genus: python")
morelia_instance = morelia6("Genus: morelia")
malayopython_instance = malayopython6("Genus: malayopython")
python_regius_instance = Python_regius7("ball python")
Python_molurus_instance = Python_molurus7("indian python")
Python_sebae_instance = Python_sebae7("central african rock python")
Python_bivittatus_instance = Python_bivittatus7("burmese python")
Python_natalensis_instance = Python_natalensis7("south african rock python")
Python_curtus_instance = Python_curtus7("sumatran short-tailed python")
Python_breitensteini_instance = Python_breitensteini7("borneo python")
Python_brongersmai_instance = Python_brongersmai7("blood python")
Morelia_kinghorni_instance = Morelia_kinghorni7("australian scrub python")
Morelia_spilota_instance = Morelia_spilota7("Scarpet python")
Morelia_viridis_instance = Morelia_viridis7("green tree python")
Malayopython_timoriensis_instance = Malayopython_timoriensis7("timor python")

def ball():
    python_regius_instance.animal_properties()
    print("\n" * 2)

def indian():
    Python_molurus_instance.animal_properties()
    print("\n" *2)

def centralrock():
    Python_sebae_instance.animal_properties()
    print("\n" *2)

def burmese():
    Python_bivittatus_instance.animal_properties()
    print("\n" *2)

def southrock():
    Python_natalensis_instance.animal_properties()
    print("\n" *2)

def sumatran():
    Python_curtus_instance.animal_properties()
    print("\n" *2)

def borneo():
    Python_breitensteini_instance.animal_properties()
    print("\n" *2)

def blood():
    Python_brongersmai_instance.animal_properties()
    print("\n" *2)

def aussie():
    Morelia_kinghorni_instance.animal_properties()
    print("\n" *2)

def carpet():
    Morelia_spilota_instance.animal_properties()
    print("\n" *2)

def greentree():
    Morelia_viridis_instance.animal_properties()
    print("\n" *2)

def timor():
    Malayopython_timoriensis_instance.animal_properties()
    print("\n" *2)

def mainmenu(): #The mainmenu
    print("======== WELCOME TO PYTHON PICKER ========")
    print("Please pick the python you would like to know about!")
    print(" 1. Ball python \n 2. Indian python \n 3. Central african rock python \n 4. Burmese python \n 5. Southern african rock python \n 6. Sumatran short-tailed python \n 7. Borneo python \n 8. Blood python \n 9. Australian scrub python \n 10. Carpet python \n 11. Green tree python \n 12. Timor python")
    picked_snake = input()
    snakes = {'1': ball, '2': indian, '3': centralrock, '4': burmese, '5': southrock, '6': sumatran, '7': borneo, '8': blood, '9':aussie, '10': carpet, '11': greentree, '12':timor}
    if picked_snake in snakes:
        snakes[picked_snake]()
        mainmenu()
    else:
        print("Sorry! that snake is not in our index, pick a different one!")
        mainmenu()


mainmenu() #run the code
mainmenu() #run the code