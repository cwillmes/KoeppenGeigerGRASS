#!/usr/bin/python

import os
import sys
 
gisbase = os.environ['GISBASE'] = "/usr/lib/grass64"
 
gisdbase = os.path.join('/home/christian/compute', "grass")
location = "FOSS4G"
mapset   = "LGM"
 
sys.path.append(os.path.join(os.environ['GISBASE'], "etc", "python"))
import grass.script as grass
import grass.script.setup as gsetup
 
gsetup.init(gisbase,
            gisdbase, location, mapset)
 
print grass.gisenv()

sp = 'LGMsample'

#Define Sample point layer
grass.run_command('v.random', output=sp, n=280000)
grass.run_command('v.db.addtable', map = sp , layer=1)
 
#define input data
precip = ["pr01", "pr02", "pr03", "pr04", "pr05", "pr06", "pr07", "pr08", "pr09", "pr10", "pr11", "pr12"]
temperature = ["tas01", "tas02", "tas03", "tas04", "tas05", "tas06", "tas07", "tas08", "tas09", "tas10", "tas11", "tas12"]

print "Interpolation of input"

for pr in precip:
	print pr
	coldef = pr + " double"
	colname = pr
	colout = pr + "bilin"
	print "Add column to sample points db"
	grass.run_command('v.db.addcol', map= sp, col=coldef)
	print "Sample Points from input"
	grass.run_command('v.what.rast', rast= pr, vect= sp, col= colname)
	print "Interpolate the points"
	grass.run_command('v.surf.bspline', input= sp, raster = colout, sie = 1, sin=1, lambda_i=1, layer=1, column=colname)


for tas in temperature:
	print tas
	coldef = tas + " double"
	colname = tas
	colout = tas + "bilin"
	print "Add column to sample points db"
	grass.run_command('v.db.addcol', map= sp, col=coldef)
	print "Sample Points from input"
	grass.run_command('v.what.rast', rast= tas, vect= sp, col= colname)
	print "Interpolate the points"
	grass.run_command('v.surf.bspline', input= sp, raster = colout, sie = 1, sin=1, lambda_i=1, layer=1, column=colname, overwrite = True)



#grass.mapcalc("pr_ann = (pr01 + pr02 + pr03 + pr04 + pr05 + pr06 + pr07 + pr08 + pr09 + pr10 + pr11 + pr12) / 12")