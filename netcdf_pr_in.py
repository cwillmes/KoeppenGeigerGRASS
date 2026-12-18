#!/usr/bin/python

import os
import sys
 
gisbase = os.environ['GISBASE'] = "/usr/lib/grass64"
 
gisdbase = os.path.join('/home/christian/data', "grassdata")
location = "KoeppenGeiger"
mapset   = "NetCDF"
 
sys.path.append(os.path.join(os.environ['GISBASE'], "etc", "python"))
import grass.script as grass
import grass.script.setup as gsetup
 
gsetup.init(gisbase,
            gisdbase, location, mapset)
 
print grass.gisenv()

#Define Month raster datasets
grass.mapcalc('jan = 0.0')
grass.mapcalc('feb = 0.0')
grass.mapcalc('mar = 0.0')
grass.mapcalc('apr = 0.0')
grass.mapcalc('may = 0.0')
grass.mapcalc('jun = 0.0')
grass.mapcalc('jul = 0.0')
grass.mapcalc('aug = 0.0')
grass.mapcalc('sep = 0.0')
grass.mapcalc('oct = 0.0')
grass.mapcalc('nov = 0.0')
grass.mapcalc('dec = 0.0')

it = 0 #iterator
allrast = 0 # all rasters conatining tas
years = 0
index = [None] * 1200  # Create list of 100 'None's

grass.message('Raster maps:')
for raster in grass.list_strings(type = 'rast'):
    if "pr_" in raster:
    	print raster
    	split_name = raster.split(".")	
    	split2 = split_name[1].split("@")
    	print split2[0]
    	index[int(split2[0])-1] = raster

for rast in index:
	#print rast
	print index[allrast]

	if it == 0: grass.mapcalc('jan = jan + ' + index[allrast])
	elif it == 1: grass.mapcalc('feb = feb + ' + index[allrast])
	elif it == 2: grass.mapcalc('mar = mar + ' + index[allrast])
	elif it == 3: grass.mapcalc('apr = apr + ' + index[allrast])
	elif it == 4: grass.mapcalc('may = may + ' + index[allrast])
	elif it == 5: grass.mapcalc('jun = jun + ' + index[allrast])
	elif it == 6: grass.mapcalc('jul = jul + ' + index[allrast])
	elif it == 7: grass.mapcalc('aug = aug + ' + index[allrast])
	elif it == 8: grass.mapcalc('sep = sep + ' + index[allrast])
	elif it == 9: grass.mapcalc('oct = oct + ' + index[allrast])
	elif it == 10: grass.mapcalc('nov = nov + ' + index[allrast])
	elif it == 11: grass.mapcalc('dec = dec + ' + index[allrast])
	allrast = allrast + 1
	it = it + 1
	if it == 12: 
		it = 0
		years = years + 1
		print str(years)

print "dataset contains " + str(allrast) + " month."  
print "dataset contains " + str(years) + " years."

print "computing arithmetic mean"
grass.mapcalc('pr01 = jan / ' + str(years))
grass.mapcalc('pr02 = feb / ' + str(years))
grass.mapcalc('pr03 = mar / ' + str(years))
grass.mapcalc('pr04 = apr / ' + str(years))
grass.mapcalc('pr05 = may / ' + str(years))
grass.mapcalc('pr06 = jun / ' + str(years))
grass.mapcalc('pr07 = jul / ' + str(years))
grass.mapcalc('pr08 = aug / ' + str(years))
grass.mapcalc('pr09 = sep / ' + str(years))
grass.mapcalc('pr10 = oct / ' + str(years))
grass.mapcalc('pr11 = nov / ' + str(years))
grass.mapcalc('pr12 = dec / ' + str(years))

print "done."

