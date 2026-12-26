# Download csv to /python/testing folder, and run script to fix grams in ingredients file

import pandas as pd
import os
import glob
import csv

def grams(food, mass, vol):
    m = mass

    # Drained and rinsed beans
    if food == "Chickpeas, drained and rinsed" or food == "Black beans, drained and rinsed" or food == "Kidney beans, drained and rinsed" or food == "Pinto beans, drained and rinsed" or food == "Cannellini beans, drained and rinsed" or food == "Great northern beans, drained and rinsed" or food == "Navy beans, drained and rinsed" or food == "Beans, drained and rinsed" or food == "Cooked black beans" or food == "Cooked navy beans" or food == "Slow Cooker Dried Beans":
        if vol == "15.5 oz can" or vol == "1 x 15.5 oz can" or vol == "15.5 oz":
            m = "255"
        elif vol == "1/2 x 15.5 oz can" or vol == "7.75 oz can" or vol == "1/2 15.5 oz can":
            m = "128"
        elif vol == "2 x 15.5 oz can" or vol == "31 oz can" or vol == "2 15.5 oz can":
            m = "510"
        elif vol == "3 x 15.5 oz can" or vol == "46.5 oz can" or vol == "3 15.5 oz can":
            m = "765"
        elif vol == "4 x 15.5 oz can" or vol == "62 oz can" or vol == "4 15.5 oz can":
            m = "1020"
        elif vol == "1 cup":
            m = "180"
        elif vol == "2 cup":
            m = "360"
        elif vol == "3/4 cup":
            m = "135"
        elif vol == "2/3 cup":
            m = "120"
        elif vol == "1/2 cup":
            m = "90"
        elif vol == "1/3 cup":
            m = "60"
        elif vol == "1/4 cup":
            m = "45"
        elif vol == "7 cup":
            m = "1260"

    # NOT drained and rinsed beans
    elif food == "Chickpeas, NOT drained or rinsed" or food == "Black beans, NOT drained or rinsed" or food == "Kidney beans, NOT drained or rinsed" or food == "Pinto beans, NOT drained or rinsed" or food == "Cannellini beans, NOT drained or rinsed" or food == "Great northern beans, NOT drained or rinsed" or food == "Navy beans, NOT drained or rinsed" or food == "Beans, NOT drained or rinsed" or food == "Navy beans, NOT drained or rinsed":
        if vol == "15.5 oz can" or vol == "1 x 15.5 oz can" or vol == "15.5 oz":
            m = "440"
        elif vol == "1/2 x 15.5 oz can" or vol == "7.75 oz can" or vol == "1/2 15.5 oz can":
            m = "220"
        elif vol == "2 x 15.5 oz can" or vol == "31 oz can" or vol == "2 15.5 oz can":
            m = "880"
        elif vol == "3 x 15.5 oz can" or vol == "46.5 oz can" or vol == "3 15.5 oz can":
            m = "1320"
        elif vol == "4 x 15.5 oz can" or vol == "62 oz can" or vol == "4 15.5 oz can":
            m = "1760"

    # Oz to g
    elif vol == "1/2 oz":
        m = "14"
    elif vol == "1 oz":
        m = "28"
    elif vol == "2 oz":
        m = "56"
    elif vol == "3 oz":
        m = "85"
    elif vol == "4 oz" or vol == "1/4 lb":
        m = "113"
    elif vol == "1/3 lb":
        m = "151"
    elif vol == "6 oz":
        m = "168"
    elif vol == "7 oz" or vol == "7 oz can":
        m = "198"
    elif vol == "8 oz" or vol == "1/2 lb":
        m = "227"
    elif vol == "2/3 lb":
        m = "302"
    elif vol == "12 oz" or vol == "3/4 lb":
        m = "340"
    elif vol == "14 oz":
        # m = "400"
        m = "396"
    elif vol == "14.5 oz" or vol == "14.5oz can" or vol == "14.5 oz can":
        m = "410"
    elif vol == "15 oz":
        m = "425"
    elif vol == "15.5oz can" or vol == "15.5 oz" or vol == "15.5 oz can":
        m = "440"
    elif vol == "16 oz" or vol == "1 lb":
        m = "454"
    elif vol == "1.3 lb":
        m = "590"
    elif vol == "1.5 lb":
        m = "681"
    elif vol == "28 oz " or vol == "28 oz can":
        m = "792"
    elif vol == "30 oz":
        m = "850"
    elif vol == "32 oz" or vol == "2 lb":
        m = "908"
    elif vol == "2.5 lb":
        m = "1135"
    elif vol == "3 lb":
        m = "1362"
    elif vol == "4 lb":
        m = "1814"
    elif vol == "5 lb":
        m = "2268"
    elif vol == "6 lb":
        m = "2724"

    # Quick nutella
    elif food == "Single Serving Quick Nutella":
        if vol == "1 serving":
            m = "54"
        elif vol == "2 serving":
            m = "108"
        elif vol == "3 serving":
            m = "162"
        elif vol == "4 serving":
            m = "216"
        elif vol == "5 serving":
            m = "270"
        elif vol == "6 serving":
            m = "324"

    # Dried fruit
    elif food == "Dates" or food == "Raisins" or food == "Prunes" or food == "Dried figs" or food == "Sweetened dried cranberries":
        if vol == "1/4 cup":
            m = "40"
        elif vol == "1/3 cup":
            m = "55"
        elif vol == "1/2 cup":
            m = "80"
        elif vol == "2/3 cup":
            m = "110"
        elif vol == "3/4 cup":
            m = "130"
        elif vol == "1 cup":
            m = "160"
        elif vol == "1.25 cup" or vol == "1 1/4 cup":
            m = "200"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "240"
        elif vol == "2 cup":
            m = "320"

    # Storebought unsweetened cranberries
    elif food == "Unweetened dried cranberries":
        if vol == "1/4 cup":
            m = "37"
        elif vol == "1/2 cup":
            m = "74"
        elif vol == "3/4 cup":
            m = "110"
        elif vol == "1 cup":
            m = "148"
        elif vol == "1 1/4 cup":
            m = "185"
        elif vol == "1 1/2 cup":
            m = "222"
        elif vol == "2 cup":
            m = "296"

    # Homemade dried cranberries
    elif food == "Homemade dried cranberries":
        if vol == "1/4 cup":
            m = "9"
        elif vol == "1/2 cup":
            m = "18"
        elif vol == "3/4 cup":
            m = "27"
        elif vol == "1 cup":
            m = "36"
        elif vol == "1 1/4 cup":
            m = "45"

    # MSG
    elif food == "MSG":
        if vol == "1/8 tsp":
            m = "0.5"
        elif vol == "1/4 tsp":
            m = "1"
        elif vol == "1/2 tsp":
            m = "2"
        elif vol == "3/4 tsp":
            m = "3"
        elif m == "1 tsp":
            m = "4"
        elif vol == "1/2 tbsp":
            m = "6"
        elif vol == "2 tsp":
            m = "8"
        elif vol == "1 tbsp":
            m = "12"

    # Salt, baking powder, baking soda
    elif food == "Salt" or food == "Baking powder" or food == "Baking soda" or food == "Potassium Chloride" or food == "Flakey salt" or food == "Flaky salt":
        if vol == "Tiny pinch":
            m = "0.06"
        if vol == "Small pinch":
            m = "0.15"
        if vol == "1/16 tsp" or vol == "Pinch":
            m = "0.38"
        elif vol == "1/8 tsp" or vol == "Large pinch" or vol == "Big pinch":
            m = "0.75"
        elif vol == "1/4 tsp":
            m = "1.5"
        elif vol == "1/2 tsp":
            m = "3"
        elif vol == "3/4 tsp":
            m = "4.5"
        elif vol == "1 tsp":
            m = "6"
        elif vol == "1.25 tsp" or vol == "1 1/4 tsp":
            m = "8"
        elif vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "9"
        elif vol == "2 tsp":
            m = "12"
        elif vol == "1 tbsp" or vol == "3 tsp":
            m = "18"

    # Avocado
    elif food == "Avocado":
        if vol == "1/2 medium":
            m = "50"
        elif vol == "1 medium":
            m = "100"
        elif vol == "2 medium":
            m = "200"
        elif vol == "3 medium":
            m = "300"
        elif vol == "4 medium":
            m = "400"
        elif vol == "5 medium":
            m = "500"
        elif vol == "6 medium":
            m = "600"

    # Bananas
    elif food == "Banana, overripe" or food == "Banana, overripe" or food == "Frozen banana" or food == "Frozen bananas, overripe" or food == "Frozen Bananas, overripe" or food == "Frozen overripe banans" or food == "Banana, overripe, or unsweetened applesauce":
        if vol == "1/2 medium":
            m = "55"
        elif vol == "1 medium":
            m = "110"
        elif vol == "2 medium":
            m = "220"
        elif vol == "3 medium":
            m = "330"
        elif vol == "4 medium":
            m = "440"
        elif vol == "5 medium":
            m = "550"
        elif vol == "6 medium":
            m = "660"

    # Frozen fruit
    elif food == "Frozen blueberries" or food == "Frozen cherries" or food == "Watermelon" or food == "Grapes" or food == "Raspberries" or food == "Frozen raspberries":
        if vol == "1/2 cup":
            m = "75"
        elif vol == "1 cup":
            m = "150"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "225"
        elif vol == "6 cup":
            m = "900"

    # Acai
    elif food == "Frozen acai puree":
        if vol == "1 packet":
            m = "100"
        elif vol == "2 packets" or vol == "2 packet":
            m = "200"
        elif vol == "3 packets" or vol == "3 packet":
            m = "300"
        elif vol == "4 packets" or vol == "4 packet":
            m = "400"

    # Mandarin orange
    elif food == "Mandarin orange":
        if vol == "1/2 medium":
            m = "44"
        elif vol == "1 medium":
            m = "88"
        elif vol == "2 medium":
            m = "176"
        elif vol == "3 medium":
            m = "264"
        elif vol == "4 medium":
            m = "352"
        elif vol == "5 medium":
            m = "440"
        elif vol == "6 medium":
            m = "528"

    # Hemp hearts
    elif food == "Hemp hearts" or food == "Hemp seeds":
        if vol == "1 tbsp":
            m = "10"
        elif vol == "2 tbsp":
            m = "20"
        elif vol == "3 tbsp":
            m = "30"
        elif vol == "1/4 cup":
            m = "40"

    # Yeast
    elif food == "Dry yeast":
        if vol == "1 tbsp":
            m = "12"

    # Salty spices
    elif food == "Chicken bouillon powder" or food == "Bouillon powder" or food == "Lemon pepper" or food == "Everything bagel seasoning":
        if vol == "1/2 tsp":
            m = "2"
        elif vol == "1 tsp":
            m = "4"
        elif vol == "1.5 tsp" or vol == "1/2 tbsp" or vol == "1 1/2 tsp":
            m = "6"
        elif vol == "2 tsp":
            m = "8"
        elif vol == "3 tsp" or vol == "1 tbsp":
            m = "12"

    # Extracts and sweeteners
    elif food == "Liquid monk fruit" or food == "Liquid stevia" or food == "Liquid stevia or monk fruit" or food == "Vanilla extract" or food == "Almond extract" or food == "Mint extract" or food == "Butter extract" or food == "Maple extract" or food == "Rum extract" or food == "Almond extract, or vanilla" or food == "Vanilla extract, or almond":
        if vol == "1/8 tsp":
            m = "0.625"
        elif vol == "1/4 tsp":
            m = "1.25"
        elif vol == "1/2 tsp":
            m = "2.5"
        elif vol == "3/4 tsp":
            m = "3.75"
        elif vol == "1 tsp":
            m = "5"
        elif vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "7.5"
        elif vol == "2 tsp":
            m = "10"
        elif vol == "3 tsp" or vol == "1 tbsp":
            m = "15"
        elif vol == "4 tsp":
            m = "20"
        elif vol == "4.5 tsp" or vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "22.5"
        elif vol == "6 tsp" or vol == "2 tbsp":
            m = "30"


    # Denser spices
    elif food == "Garlic powder" or food == "Onion powder" or food == "Black pepper, ground" or food == "Paprika" or food == "Cumin, ground" or food == "Chili powder" or food == "Cayenne pepper" or food == "Old Bay" or food == "Turmeric, ground" or food == "Black pepper" or food == "Cinnamon, ground" or food == "Cinnamon" or food == "Xanthan gum":
        if vol == "1/16 tsp":
            m = "0.19"
        elif vol == "1/8 tsp":
            m = "0.38"
        elif vol == "1/4 tsp":
            m = "0.75"
        elif vol == "1/2 tsp":
            m = "1.5"
        elif vol == "1 tsp":
            m = "3"
        elif vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "4.5"
        elif vol == "2 tsp":
            m = "6"
        elif vol == "3 tsp" or vol == "1 tbsp":
            m = "10"
        elif vol == "6 tsp" or vol == "2 tbsp":
            m = "20"
        elif vol == "9 tsp" or vol == "3 tbsp":
            m = "30"
        elif vol == "12 tsp" or vol == "4 tbsp" or vol == "1/4 cup":
            m = "40"


    # Less dense spices
    elif food == "Allspice, ground" or food == "Cloves, ground" or food == "Garam masala" or food == "Ginger, ground" or food == "Coriander, ground" or food == "Nutmeg, ground":
        if vol == "1/16 tsp":
            m = "0.13"
        elif vol == "1/8 tsp":
            m = "0.25"
        elif vol == "1/4 tsp":
            m = "0.5"
        elif vol == "1/2 tsp":
            m = "1"
        elif vol == "1 tsp":
            m = "2"
        elif vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "3"
        elif vol == "2 tsp":
            m = "4"
        elif vol == "3 tsp" or vol == "1 tbsp":
            m = "6"
        elif vol == "6 tsp" or vol == "2 tbsp":
            m = "12"

    # Milk powder
    elif food == "Buttermilk powder" or food == "Milk powder" or food == "Milk powder, skim" or food == "Milk powder, nonfat":
      if vol == "1 tbsp":
        m = "5.75"
      elif vol == "2 tbsp":
          m = "11.5"
      elif vol == "3 tbsp":
          m = "17.25"
      elif vol == "4 tbsp" or vol == "1/4 cup":
          m = "23"
      elif vol == "5 tbsp":
          m = "28.75"
      elif vol == "6 tbsp":
          m = "34.5"
      elif vol == "7 tbsp":
          m = "40.25"
      elif vol == "8 tbsp" or vol == "1/2 cup":
          m = "46"
      elif vol == "9 tbsp":
          m = "51.75"
      elif vol == "10 tbsp":
          m = "57.5"
      elif vol == "11 tbsp":
          m = "63.25"
      elif vol == "12 tbsp" or vol == "3/4 cup":
          m = "69"
      elif vol == "13 tbsp":
          m = "74.75"
      elif vol == "14 tbsp":
          m = "80.5"
      elif vol == "15 tbsp":
          m = "86.25"
      elif vol == "16 tbsp" or vol == "1 cup":
          m = "92"
      elif vol == "1 1/2 cup" or vol == "1.5 cup":
          m = "138"
      elif vol == "2 cup":
          m = "184"

    # Marmite & vegemite
    elif food == "Marmite" or food == "Vegemite" or food == "Yeast extract spread":
        if vol == "1/2 tsp":
            m = "4"
        elif vol == "1 tsp":
            m = "8"
        elif vol == "2 tsp":
            m = "16"
        elif vol == "3 tsp" or vol == "1 tbsp":
            m = "24"

    # Nutritional yeast, cocoa, psyllium
    elif food == "Nutritional yeast" or food == "Cocoa powder" or food == "Carob powder" or food == "Cacao powder" or food == "Psyllium husks, whole":
        if vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "3"
        elif vol == "1 tbsp":
            m = "5"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "7.5"
        elif vol == "2 tbsp":
            m = "10"
        elif vol == "3 tbsp":
            m = "15"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "20"
        elif vol == "5 tbsp":
            m = "25"
        elif vol == "1/3 cup":
            m = "27"
        elif vol == "6 tbsp":
            m = "30"
        elif vol == "7 tbsp":
            m = "35"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "40"
        elif vol == "9 tbsp" or vol == "1/2 cup + 1 tbsp":
            m = "45"
        elif vol == "10 tbsp" or vol == "1/2cup + 2tbsp" or vol == "1/2 cup + 2 tbsp":
            m = "50"
        elif vol == "2/3 cup":
            m = "53"
        elif vol == "11 tbsp":
            m = "55"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "60"
        elif vol == "13 tbsp":
            m = "65"
        elif vol == "14 tbsp":
            m = "70"
        elif vol == "15 tbsp":
            m = "75"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "80"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "120"
        elif vol == "2 cup":
            m = "160"

    # Herbs
    elif food == "Basil, dried" or food == "Oregano, dried" or food == "Thyme, dried" or food == "Parsley, dried" or food == "Red pepper flakes" or food == "Rosemary, dried" or food == "Italian seasoning" or food == "Cilantro, dried" or food == "Chives, dried" or food == "Dill, dried":
        if vol == "1/2 tsp":
            m = "0.5"
        elif vol == "1 tsp":
            m = "1"
        elif vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "1.5"
        elif vol == "2 tsp":
            m = "2"
        elif vol == "3 tsp" or vol == "1 tbsp":
            m = "3"
        elif vol == "6 tsp" or vol == "2 tbsp":
            m = "6"
        elif vol == "9 tsp" or vol == "3 tbsp":
            m = "9"
        elif vol == "12 tsp" or vol == "4 tbsp" or vol == "1/4 cup":
            m = "12"

    # Frosting
    elif food == "Protein Frosting, Vanilla":
        if vol == "1 tbsp": 
            m = "15"
        elif vol == "2 tbsp":
            m = "30"
        elif vol == "24 tbsp" or "1 batch":
            m = "351"
    elif food == "Protein Frosting, Chocolate":
        if vol == "1 tbsp":
            m = "17"
        elif vol == "2 tbsp":
            m = "35"
        elif vol == "24 tbsp" or "1 batch":
            m = "416"

    # Shredded chicken
    elif food == "Simple Shredded Chicken":
        if vol == "1 oz":
            m = "28"
        elif vol == "2 oz":
            m = "56"
        elif vol == "3 oz":
            m = "85"
        elif vol == "4 oz":
            m = "113"
        elif vol == "5 oz":
            m = "142"
        elif vol == "6 oz":
            m = "170"
        elif vol == "7 oz":
            m = "198"
        elif vol == "8 oz":
            m = "226"
        elif vol == "9 oz":
            m = "255"
        elif vol == "10 oz":
            m = "283"
        elif vol == "11 oz":
            m = "311"
        elif vol == "12 oz":
            m = "340"
        elif vol == "13 oz":
            m = "368"
        elif vol == "14 oz":
            m = "396"
        elif vol == "15 oz":
            m = "425"
        elif vol == "16 oz":
            m = "454"

    # PB Dressing
    elif food == "Peanut Chili Salad Dressing":
        if vol == "1 serving":
            m = "87.5"
        elif vol == "2 serving":
            m = "175"

    # Spring rolls
    elif food == "Fresh Veggie Spring Roll":
        if vol == "1 roll":
            m = "80"
        elif vol == "12 roll" or vol == "12 rolls":
            m = "954"

    # Condensed milk
    elif food == "Condensed milk" or food == "Sweetened condensed milk" or food == "Condensed milk, dairy free, sugar free" or food == "Condensed milk, sugar free" or food == "Sugar free sweetened condensed milk" or food == "Maple syrup sweetenedcondensed milk" or food == "Honey sweetened condensed milk":
        if vol == "1 tbsp":
            m = "19"
        elif vol == "2 tbsp":
            m = "39"
        elif vol == "1/4 cup":
            m = "78"
        elif vol == "1/3 cup":
            m = "104"
        elif vol == "1/2 cup":
            m = "156"
        elif vol == "2/3 cup":
            m = "208"
        elif vol == "1 cup":
            m = "312"

    # Liquids
    elif food == "Water" or food == "Apple cider" or food == "Unsweetened oat milk" or food == "Unsweetened original almond milk" or food == "Unsweetened almond milk" or food == "Unsweetened vanilla almond milk" or food == "Skim milk" or food == "Whole milk" or food == "Fairlife skim milk" or food == "Extra virgin olive oil" or food == "Soy sauce, low sodium, gluten free" or food == "Balsamic vinegar" or food == "White vinegar" or food == "Apple cider vinegar" or food == "Unsweetened applesauce" or food == "White vinegar, or apple cider vinegar" or food == "Unsweetened almond milk, or water" or food == "Unsweetened vanilla almond milk, or water" or food == "Pumpkin puree" or food == "Pumpkin Puree" or food == "Pumpkin puree, or sweet potato" or food == "Pumpkin puree, or sweet potato puree" or food == "Sweet potato puree" or food == "Sweet Potato puree, Pumpkin puree, or Butternut Squash puree" or food == "Sweet potato Puree, or Pumpkin puree" or food == "Butternut squash puree" or food == "Low sodium soy sauce" or food == "Fat free Italian dressing" or food == "Italian dressing" or food == "Lime juice" or food == "Lemon juice" or food == "Sesame oil" or food == "Evaporated milk" or food == "Fat free evaporated milk" or food == "Chicken bone broth" or food == "Chicken broth" or food == "Vegetable broth" or food == "Low sodium chicken broth" or food == "Low sodium vegetable broth" or food == "Dijon mustard" or food == "Minced garlic" or food == "Red wine vinegar" or food == "Hot sauce" or food == "Kefir, plain, 1% fat" or food == "Kefir, plain, 3.25% fat" or food == "Sour cream" or food == "Vanilla extract" or food == "Almond extract" or food == "Mint extract" or food == "Maple extract" or food == "Coconut extract" or food == "Salsa" or food == "Sauerkraut" or food == "Pickled beet juice" or food == "Buttermilk" or food == "Vodka" or food == "Fruit juice, sugar free" or food == "Cream cheese" or food == "Cream cheese, 1/3 less fat" or food == "Liquid whey, sweet" or food == "Liquid whey, acid" or food == "Liquid whey" or food == "Rum" or food == "Simple syrup" or food == "Honey mustard dressing" or food == "Lemonade, storebought" or food == "Hummus" or food == "Classic tahini hummus" or food == "Pesto" or food == "Creamy pesto dip" or food == "Hummus, storebought" or food == "Sweetened almond milk" or food == "Tzatziki" or food == "Curry paste, red" or food == "Curry paste, green":
        if vol == "1/8 tsp":
            m = "0.625"
        elif vol == "1/4 tsp":
            m = "1.25"
        elif vol == "1/2 tsp":
            m = "2.5"
        elif vol == "1 tsp":
            m = "5"
        elif vol == "1/2 tbsp":
            m = "7.5"
        elif vol == "2 tsp":
            m = "10"
        elif vol == "1 tbsp":
            m = "15"
        elif vol == "4 tsp":
            m = "20"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp" or vol == "4.5 tsp" or vol == "4 1/2 tsp":
            m = "22.5"
        elif vol == "2 tbsp":
            m = "30"
        elif vol == "3 tbsp":
            m = "45"
        elif vol == "4 tbsp" or vol == "1/4 cup" or vol == "2 fl oz":
            m = "60"
        elif vol == "5 tbsp":
            m = "75"
        elif vol == "1/3 cup":
            m = "80"
        elif vol == "6 tbsp":
            m = "90"
        elif vol == "7 tbsp":
            m = "105"
        elif vol == "1/2 cup" or vol == "8 tbsp":
            m = "120"
        elif vol == "9 tbsp" or vol == "1/2 cup + 1 tbsp":
            m = "135"
        elif vol == "10 tbsp" or vol == "1/2 cup + 2 tbsp":
            m = "150"
        elif vol == "10 1/2 tbsp":
            m = "157.5"
        elif vol == "2/3 cup":
            m = "160"
        elif vol == "3/4 cup" or vol == "12 tbsp":
            m = "180"
        elif vol == "1 cup":
            m = "240"
        elif vol == "1.25 cup" or vol == "1 1/4 cup":
            m = "300"
        elif vol == "1.33 cup" or vol == "1 1/3 cup":
            m = "320"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "360"
        elif vol == "1.67 cup" or vol == "1 2/3 cup":
            m = "400"
        elif vol == "1.75 cup" or vol == "1 3/4 cup":
            m = "420"
        elif vol == "2 cup":
            m = "480"
        elif vol == "2 1/2 cup":
            m = "600"
        elif vol == "3 cup":
            m = "720"
        elif vol == "3.375 cup" or vol == "3 3/8 cup" or vol == "3 cup + 6 tbsp":
            m = "810"
        elif vol == "4 cup":
            m = "960"
        elif vol == "5 cup":
            m = "1200"
        elif vol == "6 cup":
            m = "1440"
        elif vol == "7 cup":
            m = "1680"
        elif vol == "8 cup":
            m = "1920"
        elif vol == "9 cup":
            m = "2160"
        elif vol == "10 cup":
            m = "2400"

    # Powdered sugar & monk fruit
    elif food == "Powdered monk fruit" or food == "Powdered sugar":
        if vol == "1 tbsp":
            m = "8"
        elif vol == "2 tbsp":
            m = "16"
        elif vol == "3 tbsp":
            m = "24"
        elif vol == "4 tbsp":
            m = "32"

    # Chocolate fiber protein spread
    elif food == "Chocolate fiber protein spread":
      if vol == "1 serving":
            m = "92.4"

    # Quest bars
    elif food == "Quest Bar":
        if vol == "1 bar":
            m = "60"
        elif vol == "10 bar":
            m = "600"

    # Espresso powder
    elif food == "Instant espresso powder, decaf":
        if vol == "1/8 tsp":
            m = "0.15"
        elif vol == "1/4 tsp":
            m = "0.3"
        elif vol == "1/2 tsp":
            m = "0.6"
        elif vol == "3/4 tsp":
            m = "0.9"
        elif vol == "1 tsp":
            m = "1.2"

    # Tortillas
    elif food == "Whole wheat tortilla" or food == "Cottage cheese flatbread" or food == "Low carb wrap":
        if vol == "1 medium" or "1 tortilla":
            m = "45"
        elif vol == "2 medium" or "2 tortilla":
            m = "90"
        elif vol == "3 medium" or "3 tortilla":
            m = "135"
        elif vol == "4 medium" or "4 tortilla":
            m = "180"
        elif vol == "5 medium" or "5 tortilla":
            m = "225"
        elif vol == "6 medium" or "6 tortilla":
            m = "270"
        elif vol == "7 medium" or "7 tortilla":
            m = "315"
        elif vol == "8 medium" or "8 tortilla":
            m = "360"

    # Psyllium wrap
    elif food == "High Fiber Psyllium Wrap":
        if vol == "1 medium":
            m = "80"
        elif vol == "2 medium":
            m = "160"
        elif vol == "3 medium" :
            m = "240"
        elif vol == "4 medium":
            m = "320"

    # Oils
    elif food == "Extra virgin coconut oil" or food == "Extra virgin coconut oil, or extra virgin olive oil" or food == "Canola oil" or food == "Vegetable oil" or food == "Unsalted butter" or food == "Salted butter" or food == "Chicken fat":
        if vol == "1/2 tsp":
            m = "2.5"
        elif vol == "1 tsp":
            m = "5"
        elif vol == "1/2 tbsp":
            m = "7"
        elif vol == "2 tsp":
            m = "9"
        elif vol == "1 tbsp":
            m = "14"
        elif vol == "2 tbsp":
            m = "28"
        elif vol == "3 tbsp":
            m = "42"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "56"
        elif vol == "5 tbsp":
            m = "70"
        elif vol == "6 tbsp":
            m = "84"
        elif vol == "7 tbsp":
            m = "98"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "112"
        elif vol == "9 tbsp" or vol == "1/2 cup + 1 tbsp":
            m = "126"
        elif vol == "10 tbsp" or vol == "1/2 cup + 2 tbsp":
            m = "140"


    # Labneh cheese
    elif food == "Labneh cheese, skim" or food == "Labneh cheese, whole" or food == "Labneh cheese" or food == "Labneh":
        if vol == "1 tbsp":
            m = "15"
        elif vol == "2 tbsp":
            m = "30"
        elif vol == "3 tbsp":
            m = "45"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "60"

    # Lentils
    elif food == "Red lentils" or food == "Red split lentils" or food == "Green lentils" or food == "Brown lentils" or food == "Lentils" or food == "Dried beans" or food == "Barley":
        if vol == "1/4 cup":
            m = "48"
        elif vol == "1/3 cup":
            m = "64"
        elif vol == "1/2 cup":
            m = "96"
        elif vol == "2/3 cup":
            m = "128"
        elif vol == "3/4 cup":
            m = "144"
        elif vol == "1 cup":
            m = "192"
        elif vol == "1 1/4 cup":
            m = "240"
        elif vol == "1 1/3 cup":
            m = "256"
        elif vol == "1 1/2 cup":
            m = "288"
        elif vol == "1 2/3 cup":
            m = "320"
        elif vol == "1 3/4 cup":
            m = "336"
        elif vol == "2 cup":
            m = "384"

    # Frozen corn
    elif food == "Frozen corn":
        if vol == "1/4 cup":
            m = "34"
        elif vol == "1/3 cup":
            m = "45"
        elif vol == "1/2 cup":
            m = "68"
        elif vol == "2/3 cup":
            m = "91"
        elif vol == "3/4 cup":
            m = "102"
        elif vol == "1 cup":
            m = "136"
        elif vol == "1 1/4 cup":
            m = "170"
        elif vol == "1 1/3 cup":
            m = "181"
        elif vol == "1 1/2 cup":
            m = "204"
        elif vol == "1 2/3 cup":
            m = "227"
        elif vol == "1 3/4 cup":
            m = "238"
        elif vol == "2 cup":
            m = "272"

    # Rice paper
    elif food == "Rice paper":
        if vol == "1 medium paper" or vol == "1 medium" or vol == "1 wrapper":
            m = "8.5"
        elif vol == "2 medium paper" or vol == "2 medium" or vol == "2 wrapper":
            m = "17"
        elif vol == "3 medium paper" or vol == "3 medium" or vol == "3 wrapper":
            m = "25.5"
        elif vol == "4 medium paper" or vol == "4 medium" or vol == "4 wrapper":
            m = "34"
        elif vol == "5 medium paper" or vol == "5 medium" or vol == "5 wrapper":
            m = "42.5"
        elif vol == "6 medium paper" or vol == "6 medium" or vol == "6 wrapper":
            m = "51"
        elif vol == "7 medium paper" or vol == "7 medium" or vol == "7 wrapper":
            m = "59.5"
        elif vol == "8 medium paper" or vol == "8 medium" or vol == "8 wrapper":
            m = "68"
        elif vol == "9 medium paper" or vol == "9 medium" or vol == "9 wrapper":
            m = "76.5"
        elif vol == "10 medium paper" or vol == "10 medium" or vol == "10 wrapper":
            m = "85"
        elif vol == "11 medium paper" or vol == "11 medium" or vol == "11 wrapper":
            m = "93.5"
        elif vol == "12 medium paper" or vol == "12 medium" or vol == "12 wrapper":
            m = "102"
        elif vol == "13 medium paper" or vol == "13 medium" or vol == "13 wrapper":
            m = "110.5"
        elif vol == "14 medium paper" or vol == "14 medium" or vol == "14 wrapper":
            m = "119"
        elif vol == "15 medium paper" or vol == "15 medium" or vol == "15 wrapper":
            m = "127.5"
        elif vol == "16 medium paper" or vol == "16 medium" or vol == "16 wrapper":
            m = "136"
        elif vol == "17 medium paper" or vol == "17 medium" or vol == "17 wrapper":
            m = "144.5"
        elif vol == "18 medium paper" or vol == "18 medium" or vol == "18 wrapper":
            m = "153"
        elif vol == "19 medium paper" or vol == "19 medium" or vol == "19 wrapper":
            m = "161.5"
        elif vol == "20 medium paper" or vol == "20 medium" or vol == "20 wrapper":
            m = "170"
        elif vol == "21 medium paper" or vol == "21 medium" or vol == "21 wrapper":
            m = "178.5"
        elif vol == "22 medium paper" or vol == "22 medium" or vol == "22 wrapper":
            m = "187"
        elif vol == "23 medium paper" or vol == "23 medium" or vol == "23 wrapper":
            m = "195.5"
        elif vol == "24 medium paper" or vol == "24 medium" or vol == "24 wrapper":
            m = "204"
        elif vol == "25 medium paper" or vol == "25 medium" or vol == "25 wrapper":
            m = "212.5"
        elif vol == "26 medium paper" or vol == "26 medium" or vol == "26 wrapper":
            m = "221"
        elif vol == "27 medium paper" or vol == "27 medium" or vol == "27 wrapper":
            m = "229.5"
        elif vol == "28 medium paper" or vol == "28 medium" or vol == "28 wrapper":
            m = "238"
        elif vol == "29 medium paper" or vol == "29 medium" or vol == "29 wrapper":
            m = "246.5"
        elif vol == "30 medium paper" or vol == "30 medium" or vol == "30 wrapper":
            m = "255"
        elif vol == "31 medium paper" or vol == "31 medium" or vol == "31 wrapper":
            m = "263.5"
        elif vol == "32 medium paper" or vol == "32 medium" or vol == "32 wrapper":
            m = "272"

    # Rice
    elif food == "Brown rice" or food == "Wild rice" or food == "Quinoa":
        if vol == "1/4 cup":
            m = "45"
        elif vol == "1/3 cup":
            m = "60"
        elif vol == "1/2 cup":
            m = "90"
        elif vol == "2/3 cup":
            m = "120"
        elif vol == "3/4 cup":
            m = "135"
        elif vol == "1 cup":
            m = "180"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "270"
        elif vol == "2 cup":
            m = "360"
        elif vol == "3 cup":
            m = "540"
        elif vol == "4 cup":
            m = "720"

    # Bulgur
    elif food == "Bulgur":
        if vol == "1/3 cup":
            m = "46"
        elif vol == "1 cup":
            m = "140"

    # Empanadas / pierogi
    elif food == "Empanada/Pierogi dough":
        if vol == "12 circles" or food == "12 circle":
            m = "333"

    # Yogurt & cottage cheese
    elif food == "Nonfat cottage cheese" or food == "Plain nonfat greek yogurt" or food == "Plain whole milk greek yogurt" or food == "Vanilla Nonfat Greek Yogurt, Sugar Free" or food == "Ricotta cheese" or food == "Ricotta cheese, part skim" or food == "Vanilla Protein Greek Yogurt" or food == "Full fat cottage cheese" or food == "Vanilla nonfat greek yogurt" or food == "Plain low fat greek yogurt" or food == "Vanilla low fat greek yogurt" or food == "Vanilla whole milk greek yogurt" or food == "Vanilla Nonfat Greek Yogurt, Sugar Free":
        if vol == "1 tbsp":
            m = "14"
        elif vol == "2 tbsp":
            m = "28"
        elif vol == "1/4 cup" or vol == "4 tbsp":
            m = "56"
        elif vol == "6 tbsp":
            m = "90"
        elif vol == "1/2 cup" or vol == "8 tbsp":
            m = "113"
        elif vol == "3/4 cup":
            m = "170"
        elif vol == "1 cup":
            m = "226"
        elif vol == "1.25 cup" or vol == "1 1/4 cup":
            m = "283"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "340"
        elif vol == "1.75 cup" or vol == "1 3/4 cup":
            m = "396"
        elif vol == "2 cup":
            m = "454"
        elif vol == "3 cup":
            m = "681"
        elif vol == "4 cup":
            m = "908"
        elif food == "Vanilla Protein Greek Yogurt" and vol == "1 container":
            m = "950"

    # Pie crust
    elif food == "Healthier Graham Cracker Pie Crust" or food == "Healthier Graham Cracker Pie Crust, chocolate":
        if vol == "12 slice":
            m = "255"

    # Marzipan
    elif food == "Marzipan, homemade, with sugar" or food == "Marzipan, homemade, sugar free":
        if vol == "1 batch":
            m = "377"

    # Cashew ricotta
    elif food == "Dairy Free Cashew Ricotta Cheese":
        if vol == "1/4 cup":
            m = "56"
        elif vol == "1/2 cup":
            m = "112"
        elif vol == "3/4 cup":
            m = "168"
        elif vol == "1 cup":
            m = "224"
        elif vol == "1 1/4 cup":
            m = "280"
        elif vol == "1 1/2 cup":
            m = "336"

    # Ice cream
    elif food == "Vanilla ice cream":
        if vol == "1 cup":
            m = "135"

    # Mayo
    elif food == "Mayonnaise" or food == "Mayo" or food == "EVOO mayo recipe":
        if vol == "1 tbsp":
            m = "13.6"
        elif vol == "1 cup":
            m = "220"

    # Shredded wheat cereal
    elif food == "Shredded wheat cereal":
        if vol == "1/3 cup":
            m = "15"
        elif vol == "2/3 cup":
            m = "30"
        elif vol == "1 cup":
            m = "45"
        elif vol == "1 1/3 cup":
            m = "60"

    # Shredded cheese
    elif food == "Shredded mozzarella cheese, low moisture part skim" or food == "Cheddar cheese" or food == "Mozzarella cheese, fat free" or food == "Shredded cheddar cheese":
        if vol == "1/4 cup" or vol == "1 oz":
            m = "28"
        elif vol == "1/2 cup" or vol == "2 oz":
            m = "56"
        elif vol == "3/4 cup" or vol == "3 oz":
            m = "84"
        elif vol == "1 cup" or vol == "4 oz":
            m = "113"
        elif vol == "1 1/4 cup" or vol == "5 oz":
            m = "142"
        elif vol == "1 1/2 cup" or vol == "6 oz":
            m = "168"
        elif vol == "1 3/4 cup" or vol == "7 oz":
            m = "198"
        elif vol == "2 cup" or vol == "8 oz":
            m = "226"

    # Coconut milk
    elif food == "Coconut milk, full fat" or food == "Coconut milk, lite":
        if vol == "13.5 oz can":
            m = "405"
        elif vol == "2 x 13.5 oz can" or vol == "27 oz can":
            m = "810"

    # Oat fiber & cacao nibs
    elif food == "Oat fiber" or food == "Cacao nibs":
        if vol == "1 tsp":
            m = "3"
        elif vol == "2 tsp":
            m = "6"
        elif vol == "1 tbsp":
            m = "9"
        elif vol == "2 tbsp":
            m = "18"
        elif vol == "2 1/2 tbsp":
            m = "22.5"
        elif vol == "8 tsp":
            m = "24"
        elif vol == "3 tbsp":
            m = "27"
        elif vol == "1/4 cup" or vol == "4 tbsp":
            m = "36"
        elif vol == "1/3 cup":
            m = "48"
        elif vol == "1/2 cup" or vol == "8 tbsp":
            m = "72"
        elif vol == "2/3 cup":
            m = "96"
        elif vol == "3/4 cup" or vol == "12 tbsp":
            m = "108"
        elif vol == "1 cup":
            m = "144"
        elif vol == "1 2/3 cup":
            m = "240"
        elif vol == "1 3/4 cup":
            m = "252"

    # GF flour blend
    elif food == "Gluten free flour blend":
        if vol == "1/4 cup":
            m = "31"
        elif vol == "1/3 cup":
            m = "41"
        elif vol == "1/2 cup":
            m = "62"
        elif vol == "2/3 cup":
            m = "83"
        elif vol == "3/4 cup":
            m = "93"
        elif vol == "1 cup":
            m = "124"
        elif vol == "1 1/4 cup":
            m = "155"
        elif vol == "1 1/2 cup":
            m = "186"
        elif vol == "1 3/4 cup":
            m = "217"
        elif vol == "2 cup":
            m = "248"
        elif vol == "4 1/2 cup":
            m = "558"


    # Flours
    elif food == "Vital wheat gluten" or food == "Flour" or food == "All purpose flour" or food == "White flour" or food == "Whole wheat flour" or food == "Cornmeal" or food == "Panko breadcrumbs" or food == "Whole wheat breadcrumbs" or food == "Breadcrumbs" or food == "Millet flour" or food == "Chickpea flour" or food == "Coconut flour" or food == "Grated parmesan cheese" or food == "Unsweetened coconut flakes" or food == "Sweetened coconut flakes":
        if vol == "1 tsp":
            m = "2.5"
        elif vol == "1/2 tbsp":
            m = "3.75"
        elif vol == "2 tsp":
            m = "5"
        elif vol == "1 tbsp":
            m = "7.5"
        elif vol == "2 tbsp":
            m = "15"
        elif vol == "3 tbsp":
            m = "22.5"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "30"
        elif vol == "6 tbsp" or vol == "3/8 cup":
            m = "45"
        elif vol == "1/2 cup":
            m = "60"
        elif vol == "2/3 cup":
            m = "80"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "90"
        elif vol == "1 cup":
            m = "120"
        elif vol == "18 tbsp" or vol == "1 1/8 cup":
            m = "135"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "180"
        elif vol == "1.75 cup" or vol == "1 3/4 cup":
            m = "210"
        elif vol == "2 cup":
            m = "240"
        elif vol == "2.33 cup" or vol == "2 1/3 cup":
            m = "280"
        elif vol == "2.5 cup" or vol == "2 1/2 cup":
            m = "300"
        elif vol == "2.67 cup" or vol == "2 2/3 cup" or vol == "2.66 cup":
            m = "320"
        elif vol == "3 cup":
            m = "360"


    # Protein powder
    elif food == "Whey protein powder, unflavored" or food == "Whey protein powder, chocolate" or food == "Whey protein powder, vanilla" or food == "Nutricost Whey Unflavored Protein Powder" or food == "Casein protein powder, unflavored" or food == "Casein protein powder, chocolate" or food == "Casein protein powder, vanilla" or food == "Nutricost Casein Unflavored Protein Powder" or food == "Pea protein powder, unflavored":
        if vol == "1/4 scoop":
            m = "8"
        elif vol == "1/3 scoop":
            m = "10"
        elif vol == "1/2 scoop":
            m = "15"
        elif vol == "2/3 scoop":
            m = "20"
        elif vol == "3/4 scoop":
            m = "23"
        elif vol == "1 scoop":
            m = "30"
        elif vol == "1.33 scoop" or vol == "1 1/3 scoop":
            m = "40"
        elif vol == "1.5 scoop" or vol == "1 1/2 scoop":
            m = "45"
        elif vol == "2 scoop":
            m = "60"
        elif vol == "2.5 scoop" or vol == "2 1/2 scoop":
            m = "75"
        elif vol == "3 scoop":
            m = "90"
        elif vol == "4 scoop":
            m = "120"
        elif vol == "5 scoop":
            m = "150"
        elif vol == "6 scoop":
            m = "180"
        elif vol == "7 scoop":
            m = "210"
        elif vol == "8 scoop":
            m = "240"

    # Pumpkin Protein Pops
    elif food == "Pumpkin Protein Pops":
        if vol == "1 ball" or vol == "1 pop":
            m = "21.6"

    # PB cups
    elif food == "Reese's Peanut Butter Cups":
        if vol == "3 mini":
            m = "25"

    # Nuts
    elif food == "Almonds" or food == "Walnuts" or food == "Cashews" or food == "Pistachios" or food == "Pecans" or food == "Macadamia nuts" or food == "Hazelnuts" or food == "Brazil nuts" or food == "Mixed nuts" or food == "Mixed nuts, unsalted" or food == "Peanuts" or food == "Pine nuts":
        if vol == "2 tbsp":
            m = "15"
        elif vol == "1/4 cup":
            m = "30"
        elif vol == "1/2 cup":
            m = "60"
        elif vol == "2/3 cup":
            m = "85"
        elif vol == "3/4 cup":
            m = "90"
        elif vol == "1 cup":
            m = "120"
        elif vol == "1 1/2 cup":
            m = "180"
        elif vol == "2 cup":
            m = "256"

    # Jelly
    elif food == "Low sugar berry jam" or food == "Strawberry chia jam" or food == "Jelly" or food == "Jelly, reduced sugar" or food == "Berry jam":
        if vol == "1 tbsp":
            m = "19"
        elif vol == "2 tbsp":
            m = "38"
        elif vol == "3 tbsp":
            m = "57"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "76"
        elif vol == "5 tbsp":
            m = "95"
        elif vol == "6 tbsp":
            m = "114"
        elif vol == "7 tbsp":
            m = "133"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "152"
        elif vol == "9 tbsp":
            m = "171"
        elif vol == "10 tbsp":
            m = "190"
        elif vol == "11 tbsp":
            m = "209"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "228"
        elif vol == "13 tbsp":
            m = "247"
        elif vol == "14 tbsp":
            m = "266"
        elif vol == "15 tbsp":
            m = "285"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "304"

    # Pumpkin seeds
    elif food == "Raw whole pumpkin seeds":
        if vol == "1/2 cup":
            m = "31"
        elif vol == "1 cup":
            m = "62"
        elif vol == "1 1/2 cup":
            m = "94"

    # Nut butters & sauce
    elif food == "Almond butter" or food == "Peanut butter" or food == "Natural peanut butter" or food == "Natural peanut butter, or tahini" or food == "Walnut butter" or food == "Cashew butter" or food == "Sunflower seed butter" or food == "Sunflower butter" or food == "Pistachio butter" or food == "Pumpkin seed butter" or food == "Tahini, or any other nut/seed butter" or food == "Tahini" or food == "Nutella" or food == "Protein nutella" or food == "Pea butter" or food == "Simple pasta sauce" or food == "Creamy peanut butter" or food == "Sweet Baby Ray's BBQ Sauce" or food == "Sweet Baby Ray's BBQ Sauce, sugar free":
        if vol == "1 tsp":
            m = "6"
        elif vol == "1/2 tbsp":
            m = "8"
        elif vol == "1 tbsp":
            m = "16"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "24"
        elif vol == "2 tbsp":
            m = "32"
        elif vol == "2.5 tbsp" or vol == "2 1/2 tbsp":
            m = "40"
        elif vol == "3 tbsp":
            m = "48"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "64"
        elif vol == "5 tbsp":
            m = "80"
        elif vol == "6 tbsp":
            m = "96"
        elif vol == "7 tbsp":
            m = "112"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "128"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "196"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "256"
        elif vol == "20 tbsp" or vol == "1 1/4 cup":
            m = "320"
        elif vol == "1 1/3 cup":
            m = "341"
        elif vol == "1 1/2 cup":
            m = "384"
        elif vol == "2 cup":
            m = "512"
        elif vol == "3 cup":
            m = "768"

    # Miso
    elif food == "Miso" or food == "Miso paste":
        if vol == "1/2 tbsp":
            m = "8.5"
        elif vol == "1 tbsp":
            m = "17"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "25.5"
        elif vol == "2 tbsp":
            m = "34"
        elif vol == "3 tbsp":
            m = "51"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "68"
        elif vol == "5 tbsp":
            m = "85"
        elif vol == "6 tbsp":
            m = "102"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "136"

    # Whipped cream
    elif food == "Aquafaba Whipped Cream":
      if vol == "1/2 batch, about 3 cup" or vol == "1/2 batch" or vol == "3 cup" or vol == "49 tbsp":
          m = "123"
      elif vol == "1 batch, about 6 cup" or vol == "1 batch" or vol == "6 cup" or vol == "98 tbsp":
          m = "226"

    # Syrup
    elif food == "Sugar free syrup" or food == "Sugar free syrup, or maple syrup or honey" or food == "Sugar free syrup, or honey or maple syrup" or food == "Sugar free syrup, or honey" or food == "Sugar free syrup, or maple syrup" or food == "Sugar free syrup, optional" or food == "Maple syrup" or food == "Maple syrup, or honey" or food == "Agave" or food == "Agave syrup" or food == "Date syrup" or food == "High Fiber Inulin Syrup" or food == "Homemade fruit syrup" or food == "Sugar free chocolate syrup" or food == "Sugar free chocolate syrup, homemade" or food == "Sugar free chocolate syrup, storebought" or food == "Molasses, or honey" or food == "Molasses" or food == "Blackstrap molasses" or food == "No sugar added apple spread":
        if vol == "1 tsp":
            m = "6.5"
        elif vol == "1/2 tbsp":
            m = "10"
        elif vol == "1 tbsp":
            m = "20"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "30"
        elif vol == "2 tbsp":
            m = "40"
        elif vol == "3 tbsp":
            m = "60"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "80"
        elif vol == "5 tbsp":
            m = "100"
        elif vol == "1/3 cup" or vol == "5.33 tbsp":
            m = "107"
        elif vol == "6 tbsp":
            m = "120"
        elif vol == "7 tbsp":
            m = "140"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "160"
        elif vol == "9 tbsp":
            m = "180"
        elif vol == "10 tbsp":
            m = "200"
        elif vol == "2/3 cup":
            m = "213"
        elif vol == "11 tbsp":
            m = "220"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "240"
        elif vol == "13 tbsp":
            m = "260"
        elif vol == "14 tbsp":
            m = "280"
        elif vol == "15 tbsp":
            m = "300"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "320"
        elif vol == "24 tbsp" or vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "480"
        elif vol == "2 cup":
            m = "640"


    # Honey
    elif food == "Honey" or food == "Honey, or maple syrup":
        if vol == "1 tsp":
            m = "7"
        elif vol == "1/2 tbsp":
            m = "10.5"
        elif vol == "1 tbsp":
            m = "21"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "31.5"
        elif vol == "2 tbsp":
            m = "42"
        elif vol == "3 tbsp":
            m = "63"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "84"
        elif vol == "5 tbsp":
            m = "105"
        elif vol == "1/3 cup":
            m = "112"
        elif vol == "6 tbsp":
            m = "126"
        elif vol == "7 tbsp":
            m = "147"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "168"
        elif vol == "9 tbsp":
            m = "189"
        elif vol == "10 tbsp":
            m = "210"
        elif vol == "2/3 cup":
            m = "224"
        elif vol == "11 tbsp":
            m = "231"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "252"
        elif vol == "13 tbsp":
            m = "273"
        elif vol == "14 tbsp":
            m = "294"
        elif vol == "15 tbsp":
            m = "315"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "336"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "504"

    # Cucumber
    elif food == "Cucumber":
        if vol == "1/2 cup":
            m = "52"
        elif vol == "1 cup":
            m = "104"
        elif vol == "2 cup":
            m = "208"
        elif vol == "0.5 cucumber" or vol == "1/2 cucumber" or vol == "1/2 large" or vol == "0.5 large":
            m = "150"
        elif vol == "1 cucumber":
            m = "300"

    # Potatoes
    elif food == "Potato":
        if vol == "4 medium" or vol == "4 potato medium":
            m = "1129"
        elif vol == "4 large" or vol == "4 potato large":
            m = "1476"

    # Sweet potatoes
    elif food == "Sweet potato":
        if vol == "1 small":
            m = "125"
        elif vol == "2 small":
            m = "250"
        elif vol == "3 small":
            m = "375"
        elif vol == "4 small":
            m = "500"
        elif vol == "5 small":
            m = "625"
        elif vol == "6 small":
            m = "750"
        elif vol == "1 medium":
            m = "170"
        elif vol == "2 medium":
            m = "340"
        elif vol == "3 medium":
            m = "510"
        elif vol == "4 medium":
            m = "680"
        elif vol == "5 medium":
            m = "850"
        elif vol == "6 medium":
            m = "1020"

    # Sweet potato toast
    elif food == "Sweet potato toast":
        if vol == "1 slice":
            m = "35"
        elif vol == "2 slice":
            m = "70"
        elif vol == "3 slice":
            m = "105"
        elif vol == "4 slice":
            m = "140"

    # Pumpkin
    elif food == "Pumpkin" or food == "Pumpkin, raw" or food == "Sugar pumpkin":
        if vol == "6.586 cup":
            m = "764"

    # Radishes
    elif food == "Radish":
        if vol == "1 bunch":
            m = "200"

    # Cabbage
    elif food == "Red cabbage" or food == "Green cabbage" or food == "Cabbage":
        if vol == "1/4 head" or vol == "0.25 head, medium":
            m = "210"

    # Onions
    elif food == "Onion":
        if vol == "1/2 medium":
            m = "55"
        elif vol == "1 medium":
            m = "110"
        elif vol == "2 medium":
            m = "220"
        elif vol == "3 medium":
            m = "330"
        elif vol == "4 medium":
            m = "440"
        elif vol == "5 medium":
            m = "550"

    # Scallions
    elif food == "Scallion":
        if vol == "1 bunch" or vol == "2/3 cup":
            m = "67"

    # Carrots
    elif food == "Carrots":
        if vol == "1 medium":
            m = "100"
        elif vol == "2 medium":
            m = "200"
        elif vol == "3 medium":
            m = "300"
        elif vol == "4 medium":
            m = "400"
        elif vol == "5 medium":
            m = "500"
        elif vol == "1 large":
            m = "72"

    # Zucchini
    elif food == "Zucchini" or food == "Yellow squash":
        if vol == "1/2 medium":
            m = "60"
        elif vol == "1 medium":
            m = "125"
        elif vol == "2 medium":
            m = "250"
        elif vol == "3 medium":
            m = "375"
        elif vol == "4 medium":
            m = "500"
        elif vol == "5 medium":
            m = "625"
        elif vol == "5 large":
            m = "1200"

    # Eggplant
    elif food == "Eggplant":
        if vol == "1/2 large":
            m = "250"
        elif vol == "1 large":
            m = "500"
        elif vol == "2 large":
            m = "1000"

    # Peppers
    elif food == "Bell pepper":
        if vol == "1/2 medium":
            m = "60"
        elif vol == "1 medium":
            m = "120"
        elif vol == "2 medium":
            m = "240"
        elif vol == "3 medium":
            m = "360"
        elif vol == "4 medium":
            m = "480"
        elif vol == "5 medium":
            m = "600"

    # Jalapenos
    elif food == "Jalapeno":
        if vol == "1 medium":
            m = "20"

    # Tomato paste
    elif food == "Tomato paste" or food == "Tomato paste, canned":
        if vol == "1 can":
            m = "168"

    # Tomatoes
    elif food == "Tomato":
        if vol == "1/2 medium":
            m = "50"
        elif vol == "1 medium":
            m = "100"
        elif vol == "2 medium":
            m = "200"
        elif vol == "3 medium":
            m = "300"
        elif vol == "4 medium":
            m = "400"
        elif vol == "5 medium":
            m = "500"


    # Lettuce
    elif food == "Lettuce" or food == "Romaine lettuce":
        if vol == "1/2 head" or vol == "4 oz":
            m = "113"
        elif vol == "1 head"  or vol == "8 oz, about 2 heads" or vol == "8 oz":
            m = "226"
        elif vol == "2 heads" or vol == "2 head":
            m = "454"
        elif vol == "3 medium":
            m = "360"
        elif vol == "4 medium":
            m = "480"
        elif vol == "5 medium":
            m = "600"
        elif vol == "12 leaves" or vol == "12 leaf inner":
            m = "72"

    # Powdered pb
    elif food == "Powdered peanut butter":
        if vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "3"
        elif vol == "1 tbsp":
            m = "6"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "9"
        elif vol == "2 tbsp":
            m = "12"
        elif vol == "3 tbsp":
            m = "18"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "24"
        elif vol == "5 tbsp":
            m = "30"
        elif vol == "1/3 cup":
            m = "32"
        elif vol == "6 tbsp":
            m = "36"
        elif vol == "7 tbsp":
            m = "42"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "48"
        elif vol == "9 tbsp":
            m = "54"
        elif vol == "10 tbsp" or vol == "1/2cup + 2tbsp" or vol == "1/2 cup + 2 tbsp":
            m = "60"
        elif vol == "2/3 cup":
            m = "64"
        elif vol == "11 tbsp":
            m = "66"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "72"
        elif vol == "13 tbsp":
            m = "78"
        elif vol == "14 tbsp":
            m = "84"
        elif vol == "15 tbsp":
            m = "90"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "96"
        elif vol == "24 tbsp" or vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "144"


    # Chia seeds
    elif food == "Chia seeds":
        if vol == "1/2 tbsp" or vol == "1.5 tsp":
            m = "6"
        elif vol == "1 tbsp":
            m = "12"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "18"
        elif vol == "2 tbsp":
            m = "24"
        elif vol == "3 tbsp":
            m = "36"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "48"
        elif vol == "5 tbsp":
            m = "60"
        elif vol == "1/3 cup":
            m = "64"
        elif vol == "6 tbsp":
            m = "72"
        elif vol == "7 tbsp":
            m = "84"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "96"
        elif vol == "9 tbsp":
            m = "108"
        elif vol == "10 tbsp":
            m = "120"
        elif vol == "2/3 cup":
            m = "128"
        elif vol == "11 tbsp":
            m = "132"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "144"
        elif vol == "13 tbsp":
            m = "156"
        elif vol == "14 tbsp":
            m = "168"
        elif vol == "15 tbsp":
            m = "180"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "192"


    # Oat flour
    elif food == "Oat flour" or food == "Oat flour, or almond flour" or food == "Oat flour, or almond":
        if vol == "1/2 tbsp" or vol == "1.5 tsp":
            m = "3"
        elif vol == "1 tbsp":
            m = "6"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "9"
        elif vol == "2 tbsp":
            m = "11"
        elif vol == "3 tbsp":
            m = "17"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "23"
        elif vol == "5 tbsp":
            m = "28"
        elif vol == "1/3 cup":
            m = "30"
        elif vol == "6 tbsp":
            m = "34"
        elif vol == "7 tbsp":
            m = "39"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "45"
        elif vol == "9 tbsp" or vol == "1/2cup + 1tbsp" or vol == "1/2 cup + 1 tbsp":
            m = "51"
        elif vol == "10 tbsp":
            m = "56"
        elif vol == "2/3 cup":
            m = "60"
        elif vol == "11 tbsp":
            m = "62"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "68"
        elif vol == "13 tbsp":
            m = "73"
        elif vol == "14 tbsp":
            m = "79"
        elif vol == "15 tbsp":
            m = "84"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "90"
        elif vol == "17 tbsp" or vol == "1cup + 1tbsp" or vol == "1 cup + 1 tbsp" or vol == "Heaping cup" or vol == "1 heaping cup" or vol == "1 Heaping cup":
            m = "96"
        elif vol == "18 tbsp" or vol == "1cup + 2tbsp" or vol == "1 cup + 2 tbsp":
            m = "101"
        elif vol == "1.25 cup" or vol == "1 1/4 cup":
            m = "113"
        elif vol == "1.33 cup" or vol == "1 1/3 cup":
            m = "120"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "135"
        elif vol == "1.67 cup" or vol == "1.66 cup" or vol == "1 2/3 cup":
            m = "150"
        elif vol == "1.75 cup" or vol == "1 3/4 cup":
            m = "158"
        elif vol == "2 cup":
            m = "180"
        elif vol == "2.5 cup" or vol == "2 1/2 cup":
            m = "225"
        elif vol == "2.67 cup" or vol == "2 2/3 cup" or vol == "2.66 cup":
            m = "240"
        elif vol == "3 cup":
            m = "270"


    # Almond flour
    elif food == "Almond flour" or food == "Almond flour, or oat flour" or food == "Almond flour, or oat" or food == "Almond flour (or whole nuts)":
        if vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "3.5"
        elif vol == "1 tbsp":
            m = "7"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "10.5"
        elif vol == "2 tbsp":
            m = "14"
        elif vol == "3 tbsp":
            m = "21"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "28"
        elif vol == "5 tbsp":
            m = "35"
        elif vol == "1/3 cup":
            m = "37"
        elif vol == "6 tbsp":
            m = "42"
        elif vol == "7 tbsp":
            m = "49"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "56"
        elif vol == "9 tbsp":
            m = "63"
        elif vol == "10 tbsp":
            m = "70"
        elif vol == "2/3 cup":
            m = "75"
        elif vol == "11 tbsp":
            m = "77"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "84"
        elif vol == "13 tbsp":
            m = "91"
        elif vol == "14 tbsp":
            m = "98"
        elif vol == "15 tbsp":
            m = "105"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "112"
        elif vol == "17 tbsp" or vol == "1cup + 1tbsp" or vol == "1 cup + 1 tbsp" or vol == "Heaping cup" or vol == "1 heaping cup" or vol == "1 Heaping cup":
            m = "119"
        elif vol == "18 tbsp" or vol == "1cup + 2tbsp" or vol == "1 cup + 2 tbsp":
            m = "126"
        elif vol == "1.25 cup" or vol == "1 1/4 cup" or vol == "20 tbsp":
            m = "140"
        elif vol == "1.33 cup" or vol == "1 1/3 cup":
            m = "149"
        elif vol == "1.5 cup" or vol == "1 1/2 cup" or vol == "24 tbsp":
            m = "168"
        elif vol == "26 tbsp":
            m = "182"
        elif vol == "1.67 cup" or vol == "1.66 cup" or vol == "1 2/3 cup":
            m = "187"
        elif vol == "1.75 cup" or vol == "1 3/4 cup" or vol == "28 tbsp":
            m = "196"
        elif vol == "2 cup" or vol == "32 tbsp":
            m = "224"
        elif vol == "2 cup + 2 tbsp" or vol == "34 tbsp":
            m = "238"
        elif vol == "2.5 cup" or vol == "2 1/2 cup" or vol == "40 tbsp":
            m = "280"
        elif vol == "3 cup" or vol == "48 tbsp":
            m = "336"
        elif vol == "3.5 cup" or vol == "3 1/2 cup" or vol == "56 tbsp":
            m = "392"


    # Oats
    elif food == "Rolled oats" or food == "Quick oats" or food == "Rolled oats, or quick oats" or food == "Rolled oats, or quick" or food == "Quick oats, or rolled oats" or food == "Quick oats, or rolled" or food == "Quick oats, or oat flour" or food == "Rolled oats, or oat flour":
        if vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tsp":
            m = "2.5"
        elif vol == "1 tbsp":
            m = "5"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "7.5"
        elif vol == "2 tbsp":
            m = "10"
        elif vol == "3 tbsp":
            m = "15"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "20"
        elif vol == "5 tbsp":
            m = "25"
        elif vol == "1/3 cup":
            m = "27"
        elif vol == "6 tbsp":
            m = "30"
        elif vol == "7 tbsp":
            m = "35"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "40"
        elif vol == "9 tbsp":
            m = "45"
        elif vol == "10 tbsp":
            m = "50"
        elif vol == "2/3 cup":
            m = "53"
        elif vol == "11 tbsp":
            m = "55"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "60"
        elif vol == "13 tbsp":
            m = "65"
        elif vol == "14 tbsp":
            m = "70"
        elif vol == "15 tbsp":
            m = "75"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "80"
        elif vol == "17 tbsp" or vol == "1cup + 1tbsp" or vol == "1 cup + 1 tbsp" or vol == "Heaping cup" or vol == "1 heaping cup" or vol == "1 Heaping cup":
            m = "85"
        elif vol == "18 tbsp" or vol == "1cup + 2tbsp" or vol == "1 cup + 2 tbsp":
            m = "90"
        elif vol == "1.25 cup" or vol == "1 1/4 cup":
            m = "100"
        elif vol == "1.33 cup" or vol == "1 1/3 cup":
            m = "107"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "120"
        elif vol == "1.67 cup" or vol == "1.66 cup" or vol == "1 2/3 cup":
            m = "133"
        elif vol == "1.75 cup" or vol == "1 3/4 cup":
            m = "140"
        elif vol == "2 cup":
            m = "160"
        elif vol == "2.5 cup" or vol == "2 1/2 cup":
            m = "200"
        elif vol == "3 cup":
            m = "240"


    # Ground Flaxseed
    elif food == "Ground flaxseed":
        if vol == "1/2 tbsp" or vol == "1.5 tsp" or vol == "1 1/2 tbsp":
            m = "3.25"
        elif vol == "1 tbsp":
            m = "6.5"
        elif vol == "1.5 tbsp" or vol == "1 1/2 tbsp":
            m = "9.75"
        elif vol == "2 tbsp":
            m = "13"
        elif vol == "3 tbsp":
            m = "20"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "26"
        elif vol == "5 tbsp":
            m = "33"
        elif vol == "1/3 cup":
            m = "35"
        elif vol == "6 tbsp":
            m = "39"
        elif vol == "7 tbsp":
            m = "46"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "52"
        elif vol == "9 tbsp":
            m = "59"
        elif vol == "10 tbsp":
            m = "65"
        elif vol == "2/3 cup":
            m = "69"
        elif vol == "11 tbsp":
            m = "72"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "78"
        elif vol == "13 tbsp":
            m = "85"
        elif vol == "14 tbsp":
            m = "91"
        elif vol == "15 tbsp":
            m = "98"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "104"
        elif vol == "17 tbsp" or vol == "1cup + 1tbsp" or vol == "1 cup + 1 tbsp" or vol == "Heaping cup" or vol == "1 heaping cup" or vol == "1 Heaping cup":
            m = "111"
        elif vol == "18 tbsp" or vol == "1cup + 2tbsp" or vol == "1 cup + 2 tbsp":
            m = "117"
        elif vol == "1.25 cup" or vol == "1 1/4 cup":
            m = "130"
        elif vol == "1.33 cup" or vol == "1 1/3 cup":
            m = "138"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "156"
        elif vol == "1.67 cup" or vol == "1.66 cup" or vol == "1 2/3 cup":
            m = "174"
        elif vol == "1.75 cup" or vol == "1 3/4 cup":
            m = "182"
        elif vol == "2 cup":
            m = "208"
        elif vol == "2.5 cup" or vol == "2 1/2 cup":
            m = "260"
        elif vol == "3 cup":
            m = "312"


    # Chocolate chips
    elif food == "90% chocolate" or food == "85% chocolate" or food == "Sugar free chocolate chips" or food == "Chocolate chips" or food == "Semisweet chocolate chips" or food == "Semi-sweet chocolate chips" or food == "Semisweet chocolate chips (optional)" or food == "Dark chocolate chips" or food == "100% chocolate" or food == "70% chocolate" or food == "50% chocolate" or food == "Allulose chocolate bar" or food == "Chocolate chips" or food == "White chocolate chips" or food == "Tangy white chocolate" or food == "Sugar free chocolate bar" or food == "Chocolate free chocolate" or food == "Sugar free white chocolate" or food == "Monk fruit chocolate chunks":
        if vol == "1 tsp":
            m = "5"
        elif vol == "1/2 tbsp":
            m = "7.5"
        elif vol == "1 tbsp":
            m = "15"
        elif vol == "2 tbsp":
            m = "30"
        elif vol == "4 tbsp" or vol == "1/4 cup" or vol == "3 tbsp":
            m = "45"
        elif vol == "1/3 cup":
            m = "60"
        elif vol == "1/2 cup":
            m = "90"
        elif vol == "3/4 cup":
            m = "135"
        elif vol == "1 cup":
            m = "180"
        elif vol == "1/2 oz":
            m = "14"
        elif vol == "1 oz":
            m = "28"
        elif vol == "1 1/2 oz":
            m = "42"
        elif vol == "2 oz":
            m = "56"
        elif vol == "2 1/2 oz":
            m = "70"
        elif vol == "3 oz":
            m = "85"
        elif vol == "3 1/2 oz":
            m = "98"
        elif vol == "4 oz":
            m = "113"
        elif vol == "4 1/2 oz":
            m = "127"
        elif vol == "5 oz":
            m = "142"
        elif vol == "5 1/2 oz":
            m = "156"
        elif vol == "6 oz":
            m = "170"
        elif vol == "6 1/2 oz":
            m = "184"
        elif vol == "7 oz":
            m = "198"
        elif vol == "7 1/2 oz":
            m = "212"
        elif vol == "8 oz":
            m = "226"

    # Eggs
    elif food == "Egg":
        if vol == "1 large":
            m = "50"
        elif vol == "2 large":
            m = "100"
        elif vol == "3 large":
            m = "150"
        elif vol == "4 large":
            m = "200"
        elif vol == "5 large":
            m = "250"
        elif vol == "6 large":
            m = "300"
        elif vol == "7 large":
            m = "350"
        elif vol == "8 large":
            m = "400"

    # Egg whites
    elif food == "Egg whites" or food == "Liquid egg whites":
        if vol == "1/4 tsp":
            m = "1.25"
        elif vol == "1/2 tsp":
            m = "2.5"
        elif vol == "1 tsp":
            m = "5"
        elif vol == "1/2 tbsp":
            m = "7.5"
        elif vol == "2 tsp":
            m = "10"
        elif vol == "1 tbsp":
            m = "15"
        elif vol == "2 tbsp":
            m = "30"
        elif vol == "1 large":
            m = "33"
        elif vol == "3 tbsp":
            m = "45"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "60"
        elif vol == "2 large":
            m = "66"
        elif vol == "5 tbsp":
            m = "75"
        elif vol == "1/3 cup":
            m = "80"
        elif vol == "6 tbsp":
            m = "90"
        elif vol == "3 large":
            m = "99"
        elif vol == "7 tbsp":
            m = "105"
        elif vol == "1/2 cup" or vol == "8 tbsp":
            m = "120"
        elif vol == "4 large":
            m = "132"
        elif vol == "2/3 cup":
            m = "160"
        elif vol == "5 large":
            m = "165"
        elif vol == "3/4 cup" or vol == "12 tbsp":
            m = "180"
        elif vol == "6 large":
            m = "198"
        elif vol == "1 cup":
            m = "240"
        elif vol == "1.25 cup" or vol == "1 1/4 cup":
            m = "300"
        elif vol == "1.33 cup" or vol == "1 1/3 cup":
            m = "320"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "360"
        elif vol == "1.67 cup" or vol == "1 2/3 cup":
            m = "400"
        elif vol == "1.75 cup" or vol == "1 3/4 cup":
            m = "420"
        elif vol == "2 cup":
            m = "480"
        elif vol == "3 cup":
            m = "720"
        elif vol == "4 cup":
            m = "960"
        elif vol == "5 cup":
            m = "1200"

    # Yolks
    elif food == "Egg yolk":
        if vol == "1 large":
            m = "17"
        elif vol == "2 large":
            m = "34"
        elif vol == "3 large":
            m = "51"
        elif vol == "4 large":
            m = "68"
        elif vol == "5 large":
            m = "85"
        elif vol == "6 large":
            m = "102"

    # Magnesium
    elif food == "Magnesium Glycinate":
        if vol == "1 scoop":
            m = "1.8"
        elif vol == "2 scoop":
            m = "3.6"
        elif vol == "3 scoop":
            m = "5.4"
        elif vol == "4 scoop":
            m = "7.2"
        elif vol == "5 scoop":
            m = "9.0"
        elif vol == "6 scoop":
            m = "10.8"


    # Creatine
    elif food == "Creatine Monohydrate":
        if vol == "1 scoop":
            m = "5"
        elif vol == "2 scoop":
            v = "10"
        elif vol == "3 scoop":
            m = "15"
        elif vol == "4 scoop":
            m = "20"
        elif vol == "5":
            m = "25"
        elif vol == "6 scoop":
            m = "30"

    # Apples
    elif food == "Apple, gala":
        if vol == "1 medium":
            m = "172"
        elif vol == "2 medium":
            m = "344"
        elif vol == "3 medium":
            m = "516"
        elif vol == "4 medium":
            m = "688"
        elif vol == "5 medium":
            m = "860"
        elif vol == "6 medium":
            m = "1032"
        elif vol == "7 medium":
            m = "1204"
        elif vol == "8 medium":
            m = "1376"
        elif vol == "9 medium":
            m = "1548"
        elif vol == "10 medium":
            m = "1720"

    # Sugar, etc.
    elif food == "Granulated sugar" or food == "Brown sugar" or food == "Granular sweetener: sugar, erythritol, stevia, etc." or food == "Allulose" or food == "Granulated monk fruit" or food == "Granulated stevia" or food == "Inulin" or food == "Coconut sugar" or food == "Date sugar" or food == "Dry yeast" or food == "High fiber sugar substitute":
        if vol == "1/2 tsp":
            m = "2"
        elif vol == "1 tsp":
            m = "4"
        elif vol == "1/2 tbsp":
            m = "6"
        elif vol == "2 tsp":
            m = "8"
        elif vol == "1 tbsp":
            m = "12"
        elif vol == "4 tsp":
            m = "16"
        elif vol == "2 tbsp":
            m = "25"
        elif vol == "3 tbsp":
            m = "38"
        elif vol == "1/4 cup" or vol == "4 tbsp":
            m = "50"
        elif vol == "14 tsp":
            m = "56"
        elif vol == "5 tbsp":
            m = "63"
        elif vol == "1/3 cup":
            m = "67"
        elif vol == "6 tbsp":
            m = "75"
        elif vol == "7 tbsp":
            m = "88"
        elif vol == "1/2 cup" or vol == "8 tbsp" or vol == "24 tsp":
            m = "100"
        elif vol == "9 tbsp":
            m = "113"
        elif vol == "10 tbsp":
            m = "125"
        elif vol == "2/3 cup":
            m = "133"
        elif vol == "11 tbsp":
            m = "138"
        elif vol == "3/4 cup" or vol == "12 tbsp":
            m = "150"
        elif vol == "13 tbsp":
            m = "163"
        elif vol == "14 tbsp":
            m = "175"
        elif vol == "15 tbsp":
            m = "188"
        elif vol == "1 cup" or vol == "16 tbsp" or vol == "48 tsp":
            m = "200"
        elif vol == "1.25 cup" or vol == "1 1/4 cup" or vol == "60 tsp":
            m = "250"
        elif vol == "1.33 cup" or vol == "1 1/3 cup":
            m = "267"
        elif vol == "1.5 cup" or vol == "1 1/2 cup":
            m = "300"
        elif vol == "1.67 cup" or vol == "1 2/3 cup":
            m = "333"
        elif vol == "1.75 cup" or vol == "1 3/4 cup":
            m = "350"
        elif vol == "2 cup":
            m = "400"
        elif vol == "2.5 cup" or vol == "2 1/2 cup":
            m = "500"

    # Pure monk fruit
    elif food == "Pure granulated monk fruit":
        if vol == "1 scoop":
            m = "0.31"
        elif vol == "2 scoop":
            m = "0.62"
        elif vol == "1/4 tsp":
            m = "0.7"
        elif vol == "3 scoop":
            m = "0.93"
        elif vol == "4 scoop":
            m = "1.24"
        elif vol == "1/2 tsp":
            m = "1.4"
        elif vol == "5 scoop":
            m = "1.55"
        elif vol == "6 scoop":
            m = "1.86"
        elif vol == "7 scoop":
            m = "2.17"
        elif vol == "8 scoop":
            m = "2.48"
        elif vol == "9 scoop":
            m = "2.79"
        elif vol == "1 tsp":
            m = "2.8"
        elif vol == "10 scoop":
            m = "3.10"
        elif vol == "1/5 tbsp":
            m = "4.2"
        elif vol == "15 scoop":
            m = "4.65"
        elif vol == "2 tsp":
            m = "5.6"
        elif vol == "20 scoop":
            m = "6.20"
        elif vol == "25 scoop":
            m = "7.75"
        elif vol == "1 tbsp":
            m = "8.4"
        elif vol == "2 tbsp":
            m = "16.8"
        elif vol == "30 scoop":
            m = "9.30"
        elif vol == "35 scoop":
            m = "10.85"
        elif vol == "40 scoop":
            m = "12.40"
        elif vol == "45 scoop":
            m = "13.95"
        elif vol == "50 scoop":
            m = "15.50"
        elif vol == "55 scoop":
            m = "17.05"
        elif vol == "60 scoop" or vol == "60 scoops":
            m = "18.60"

    # Popcorn
    elif food == "Popcorn kernels":
        if vol == "3 tbsp":
            m = "40"

    # Cornstarch
    elif food == "Cornstarch":
        if vol == "1 tsp":
            m = "3"
        elif vol == "1/2 tbsp":
            m = "4"
        elif vol == "2 tsp":
            m = "6"
        elif vol == "1 tbsp":
            m = "8"
        elif vol == "2 tbsp":
            m = "16"
        elif vol == "2.5 tbsp" or vol == "2 1/2 tbsp":
            m = "20"
        elif vol == "3 tbsp":
            m = "24"
        elif vol == "1/4 cup" or vol == "4 tbsp":
            m = "32"
        elif vol == "5 tbsp":
            m = "40"
        elif vol == "6 tbsp":
            m = "48"
        elif vol == "7 tbsp":
            m = "56"
        elif vol == "1/2 cup" or vol == "8 tbsp":
            m = "64"
        elif vol == "9 tbsp":
            m = "72"
        elif vol == "10 tbsp":
            m = "80"
        elif vol == "2/3 cup":
            m = "85"
        elif vol == "11 tbsp":
            m = "88"
        elif vol == "3/4 cup" or vol == "12 tbsp":
            m = "96"
        elif vol == "13 tbsp":
            m = "104"
        elif vol == "14 tbsp":
            m = "112"
        elif vol == "15 tbsp":
            m = "120"
        elif vol == "1 cup" or vol == "16 tbsp":
            m = "128"

    # Sourdough
    elif food == "Sourdough starter":
        if vol == "1/2 cup":
            m = "120"
        elif vol == "1 cup":
            m = "240"
        elif vol == "2 cup":
            m = "480"

    # Baguette
    elif food == "Whole wheat baguette":
        if vol == "1 baguette" or vol == "1 medium":
            m = "190"

    # Flatbread
    elif food == "Sourdough Discard Flatbread":
        if vol == "1 medium" or vol == "1 flatbread":
            m = "48"
        elif vol == "2 medium" or vol == "2 flatbread" or vol == "2 flatbreads":
            m = "96"

    # Lactase
    elif food == "Lactase enzyme":
        if vol == "2 scoops" or vol == "2 scoops, 1 serving" or vol == "1 serving":
            m = "10"
        elif vol == "12 scoops" or vol == "12 scoops, 6 servings" or vol == "6 servings":
            m = "60"
        elif vol == "16 scoops" or vol == "16 scoops, 8 servings" or vol == "8 servings":
            m = "80"

    # Tomato turkey tacos
    elif food == "Tomato Turkey Tacos":
        if vol == "1 serving":
            m = "126"
        elif vol == "5 serving" or vol == "1 batch":
            m = "630"

    # Cilantro lime rice
    elif food == "Cilantro Lime Brown Rice":
        if vol == "1 serving":
            m = "120"
        elif vol == "5 serving" or vol == "1 batch":
            m = "600"

    # Fajita peppers
    elif food == "Sauteed Fajita Peppers":
        if vol == "1 serving":
            m = "180"
        elif vol == "5 serving" or vol == "1 batch":
            m = "900"

    # BTB
    elif food == "Better Than Bouillon":
        if vol == "1 tsp":
            m = "6"
        elif vol == "2 tsp":
            m = "12"
        elif vol == "3 tsp" or vol == "1 tbsp":
            m = "18"
        elif vol == "4 tsp":
            m = "24"

    # Fresh herbs
    elif food == "Cilantro, fresh" or food == "Mint, fresh" or food == "Parsley, fresh" or food == "Dill, fresh" or food == "Basil, fresh" or food == "Oregano, fresh" or food == "Thyme, fresh" or food == "Rosemary, fresh" or food == "Sage, fresh" or food == "Tarragon, fresh":
        if vol == "1 tbsp":
            m = "1"
        elif vol == "2 tbsp":
            m = "2"
        if vol == "1/3 cup":
            m = "5"
        elif vol == "10 sprigs":
            m = "10"
        elif vol == "2 cup":
            m = "32"
        elif vol == "2 1/2 cup":
            m = "40"
        elif vol == "3 cup chopped" or vol == "1 bunch":
            m = "180"

    # Electrolyte powder
    elif food == "Homemade electrolyte powder" or food == "Homemade electrolyte powder, glycinate" or food == "Homemade electrolyte powder, citrate":
        if vol == "1/2 serving":
            m = "1.7"
        elif vol == "1 serving":
            m = "3.4"

    # Electrolye mix with granulated monk fruit
    elif food == "Electrolyte mix, base":
      if vol == "1 serving":
          m = "3"

    # True fruit flavors
    elif food == "True Lemon" or food == "True Lime" or food == "True Grapefruit":
        if vol == "1 packet":
            m = "0.8"

    # Citric acid
    elif food == "Citric acid":
        if vol == "1/4 tsp":
            m = "2"
        elif vol == "2 1/2 tbsp":
            m = "60"
        elif vol == "5 tbsp":
            m = "120"

    # Rice crispy treats
    elif food == "Rice crispy treats":
        if vol == "1 bar" or vol == "1 serving":
            m = "22"

    # Gelatin
    elif food == "Gelatin":
        if vol == "1 tbsp":
            m = "10"
        elif vol == "2 tbsp":
            m = "20"
        elif vol == "3 tbsp":
            m = "30"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "40"

    # Fluff
    elif food == "Marshmallow fluff" or food == "Marshmallow fluff, homemade" or food == "Marshmallow fluff, storebought" or food == "Fluff":
        if vol == "1 tbsp":
            m = "6"
        elif vol == "2 tbsp":
            m = "12"
        elif vol == "3 tbsp":
            m = "18"
        elif vol == "4 tbsp" or vol == "1/4 cup":
            m = "24"
        elif vol == "8 tbsp" or vol == "1/2 cup":
            m = "48"
        elif vol == "12 tbsp" or vol == "3/4 cup":
            m = "72"
        elif vol == "16 tbsp" or vol == "1 cup":
            m = "96"
        elif vol == "2 cup" or vol == "32 tbsp":
            m = "192"
        elif vol == "3 cup" or vol == "48 tbsp":
            m = "288"
        elif vol == "4 cup" or vol == "64 tbsp":
            m = "384"
        elif vol == "5 cup" or vol == "80 tbsp":
            m = "480"

    # Puffed rice
    elif food == "Puffed rice cereal":
        if vol == "1/2 cup":
            m = "8"
        elif vol == "1 cup":
            m = "16"
        elif vol == "1 1/2 cup":
            m = "24"
        elif vol == "2 cup":
            m = "32"
        elif vol == "3 cup":
            m = "48"
        elif vol == "4 cup":
            m = "64"
        elif vol == "5 cup":
            m = "80"
        elif vol == "5 1/2 cup":
            m = "88"
        elif vol == "6 cup":
            m = "96"

    # Biscoff
    elif food == "Biscoff cookies":
        if vol == "1 cookie" or vol == "1 cookies":
            m = "7.75"
        elif vol == "2 cookie" or vol == "2 cookies":
            m = "15.5"
        elif vol == "12 cookie" or vol == "12 cookies":
            m = "93"
        elif vol == "13 cookie" or vol == "13 cookies":
            m = "100"

    return m

def main(path = ""):

    os.system('cls')

    if path == "":
        # path to csv files
        # path = r"C:\Users\mets1\Documents\website\_data\*-ing.csv"
        path = r"C:\Users\mets1\Documents\website\python\testing\*-ing.csv"
        # path = r"C:\Users\mets1\Documents\GitHub\pscally1005.github.io\_data\*-ing.csv"
        # path = r"C:\Users\mets1\Documents\GitHub\pscally1005.github.io\python\testing\*-ing.csv"
        print("empty path")

    # loop through all the files
    changed = 0
    for fname in glob.glob(path):

        with open(fname, 'r+', newline='') as csvfile:
            spamreader = csv.reader(csvfile, delimiter=',', quotechar='"')

            i = 0
            for row in spamreader:

                temp = fname[:-4] + "-temp.csv"

                if len(row) == 4 and i != 0:
                    row[1] = grams(row[0], row[1], row[3])
                    line = '"' + row[0] + '",' + str(row[1]) + ',' + row[2] + ',"' + row[3] + '"\n'
                else:
                    line = ','.join(row) + "\n"

                with open(temp, 'a') as fout:
                    fout.writelines(line)

                i = i+1

        os.remove(fname)
        os.rename(temp, fname)
        print(fname)
        changed += 1

    print(str(changed) + " files updated")

if __name__ == '__main__':
    main()
