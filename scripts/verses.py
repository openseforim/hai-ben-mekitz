"""Check Bible references against the Tanakh on disk: show "Judg 14:3" | find "words" | check data/part-01.en.txt"""
import runpy

runpy.run_module("oskit.verses", run_name="__main__")
