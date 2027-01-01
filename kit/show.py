"""Preview a few icons: python3 show.py bell folder-star sparkle  ->  preview.png"""
import sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sheet
n=sys.argv[1:]
sheet.sheet([f'../svg/{x}.svg' for x in n],'../preview.png',min(8,len(n)),200)
