<<<<<<< HEAD
# code.py
# This code file is for practicing how to use git, so there is no
# specific code to be implemented that is required by CS3.

# Constants:
COUNTRY_SIZE_NOT_NUMBER = "Input Error: Updated country size needs to be a number."
COUNTRY_SIZE_NEGATIVE = "Input Error: Updated country size cannot be negative."

COUNTRY_POPULATION_NOT_NUMBER = "Input Error: Updated country population needs to be a number."
COUNTRY_POPULATION_NEGATIVE = "Error: Updated population cannot be negative."
COUNTRY_LANGUAGE_NOT_TEXT = "Input Error: New language needs to be a word or text."

# from future __import__ braces  <-- This was never an option.
=======
>>>>>>> parent of a4c8069 (Added Getter and Setter Methods)
from abc import ABC , abstractmethod
from datetime import date, time, datetime
import math
import random
from enum import Enum

authors = ["Alve, Gabriel", "Chavero, Zach", "Evano, Marco"]

print("This is our program!")
print("Made by:")
for author in authors:
    print(" - ", author)

class Country:
    ACCEPTED_LANGAUGES = [] # Just add I guess

    def __init__(
        self,
        name,
        continent,
        population,
        size,
        language: list = [],
        laws: list = []
    ):
        self.name = name
        self.continent = continent
        self.population = population
        self.size = size
        self.language = language
        self.laws = laws

<<<<<<< HEAD
    # ========== Getter Methods ==========
    # Attributes are already public, but these getter methods 
    # are in case if their access level would be changed later on. 
    # This is also for being able to make setter methods, if needed.

    @property
    def name(self):
        return self.name
    
    @property
    def continent(self):
        return self.continent
    
    @property
    def population(self):
        return self.population
    
    @property
    def size(self):
        return self.size
    
    @property
    def language(self):
        return self.language
    
    @property
    def laws(self):
        return self.laws
    # ====================================
    
    def validate_continent(self, updated_continent):
        pass
    
    def validate_population(self, updated_population):

        # Note for updates:
        # Consider the fact that there could be 8 billion people in 1
        # country but the country's size is just 1 km^2.

        if not isinstance(updated_population, int):
            return False
        if updated_population < 0:
            return False

        return True

    def validate_size(
        self,
        updated_size: int | float
        ) -> tuple(bool, str):
        
        if not isinstance(updated_size, (int, float)):
            return False, COUNTRY_SIZE_NOT_NUMBER
        if updated_size < 0:
            return False, COUNTRY_SIZE_NEGATIVE

        return True

    def validate_new_language(
        self,
        new_language: str
        ) -> tuple(bool, str):
        
        if not isinstance(new_language, str):
            return False
        

    # ==================================================
    
=======
>>>>>>> parent of a4c8069 (Added Getter and Setter Methods)
    def conquer(self, country_obj):
        pass

        
    def corruption(self):
        pass

    def pass_law(self, new_law):
<<<<<<< HEAD

        self.laws.append(new_law)
    
    def add_language(self, new_language):
        is_valid_new_language, error_message = self.validate_new_language(
            new_language
        )
        if is_valid_new_language:
            self.language.append(new_language)
        else:
            print(error_message)
=======
        self.laws.append(new_law)
>>>>>>> parent of a4c8069 (Added Getter and Setter Methods)
