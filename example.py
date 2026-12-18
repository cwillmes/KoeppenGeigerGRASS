#!/usr/bin/python

import os
import sys
 
gisbase = os.environ['GISBASE'] = "/usr/lib/grass64"
 
gisdbase = os.path.join('/home/christian/dev', "grassdata")
location = "World"
mapset   = "FOSS4G"
 
sys.path.append(os.path.join(os.environ['GISBASE'], "etc", "python"))
import grass.script as grass
import grass.script.setup as gsetup
 
gsetup.init(gisbase,
            gisdbase, location, mapset)
 
print grass.gisenv()
 
#define input data

#pr

precip = ["pr02", "pr03", "pr04"]

print "Interpolation of input"
#v.surf.bspline --overwrite --verbose input=points@KoeppenGeigerInterpolated raster=tas01bilinearfrompoints sie=1 sin=1 lambda_i=1 layer=1 column=tas01

#grass.message('Raster maps:')
#for raster in grass.list_strings(type = 'rast'):
#    print raster

for pr in precip:
	print pr
	coldef = pr + " double"
	colname = pr
	colout = pr + "bilin"
	print "Add column to sample points db"
	grass.run_command('v.db.addcol', map= "points", col=coldef)
	print "Sample Points fromm input"
	grass.run_command('v.what.rast', rast= "pr01", vect= "points", col= colname)
	print "Interpolate the points"
	grass.run_command('v.surf.bspline', input= "points", raster = colout, sie = 1, sin=1, lambda_i=1, layer=1, column=colname)


#grass.mapcalc("pr_ann = (pr01 + pr02 + pr03 + pr04 + pr05 + pr06 + pr07 + pr08 + pr09 + pr10 + pr11 + pr12) / 12")