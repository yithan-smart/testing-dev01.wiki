# -*- coding: utf-8 -*-
'''
Mode priority
1. private bus    (id==3)     [1,2,3,4,5,6,7,8,9]
2. public Bus/MRT (id==1,2)   [1,2,4,5,6,7,8,9]
3. shared3        (id==6)     [4,5,6,7,8,9]
4. shared2        (id==5)     [4,5,7,8,9]
5. drive alone    (id==4)     [4,7,8,9]
6. taxi           (id==9)     [7,8,9]
7. motor          (id==7)     [7,8]
8. walk           (id==8)     [8]
'''
tour_trip_avail={}
tour_trip_avail[3]=[1,2,3,4,5,6,7,8,9]
tour_trip_avail[1]=[1,2,4,5,6,7,8,9]
tour_trip_avail[2]=[1,2,4,5,6,7,8,9]
tour_trip_avail[6]=[4,5,6,7,8,9]
tour_trip_avail[5]=[4,5,7,8,9]
tour_trip_avail[4]=[4,7,8,9]
tour_trip_avail[9]=[7,8,9]
tour_trip_avail[7]=[7,8]
tour_trip_avail[8]=[8]

##############INPUT########################
# Three tables (in database?) are used: AM, PM and zone
# you may need to change the way those tables are taken in as i was using three files to store them rather than databases
import numpy as np
file_dir='/Users/lisiyu/Desktop/Mid Term Group/Models Estimation/intermediate stop level/mode_destination/'

am=np.genfromtxt(file_dir+'AMcosts.dat',names=True)
pm=np.genfromtxt(file_dir+'PMcosts.dat',names=True)
op=np.genfromtxt(file_dir+'OPcosts.dat',names=True)
zone_employ=np.genfromtxt(file_dir+'zone_employment.txt',names=True)

# this file should contain household, personal information, tour information
# and stop informaiton 
before=np.genfromtxt(file_dir+'intermediate.txt',names=True)
f=file(file_dir+'intermediate.txt','U')
temp=f.readline()[:-1]
original_title=temp.split('\t')
f.close()

AM={};PM={}; OP={}; ZONE={}

for row in am:
	AM[(int(row['origin']),int(row['destin']))]=\
	{'distance': row['AM2dis'], \
	'car_ivt' : row['AM2Tim']/60,\
	'pub_ivt':  row['AM2ivt']/60, \
	'pub_out':  (row['AM2aux']+row['AM2wtt'])/60, \
	'car_cost_erp': row['AM2ERP']/100, \
	'pub_cost': row['AM2cos']/100}

for row in pm:
	PM[(int(row['origin']),int(row['destin']))]=\
	{'distance': row['PM2dis'], \
	'car_ivt':   row['PM2Tim']/60,\
	'pub_ivt':  row['PM2ivt']/60, \
	'pub_out':  (row['PM2aux']+row['PM2wtt'])/60, \
	'car_cost_erp': row['PM2ERP']/100, \
	'pub_cost': row['PM2cos']/100}


for row in zone_employ:
	ZONE[int(row['zone_ID'])]=\
	{'zone_id':int(row['zone_ID']),\
	'zone_code':int(row['zone_code']),\
	'employment':row['employment'],\
	'central_dummy': row['central_dummy'],\
	'parking_rate': row['parking_rate'],\
	'shop':row['shop'],
	'population':row['population'],\
	'area':row['area']}

del am; del pm; del op; del zone_employ;
##########################################



###############Headline###################
#The section produce the headline of output file, which is a txt file.

with open(file_dir+'intermediate_after.txt','w') as fout:
	#write file header
	fout.write('\t'.join(original_title))
	fout.write('\t')
	for i in range(0,1092):
		fout.write('shop_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('employment_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('population_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('area_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('central_dummy_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('cost_car_ERP_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('cost_car_OP_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('cost_car_parking_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('cost_public_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('tt_car_ivt_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('tt_public_ivt_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('tt_public_out_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('walk_distance1_'+str(i+1)+'\t')
	for i in range(0,1092):
		fout.write('walk_distance2_'+str(i+1)+'\t')
	for i in range(0,1092*9):
		fout.write('avail_'+str(i+1)+'\t')
	fout.write('combined_violation')
	fout.write('\n')
	counter=0
	for row in before:
		if (int(row['stop_type'])>0 and int(row['combine_choice'])>=0 and int(row['origin_mtz'])>0 and \
			int(row['destination_mtz'])>0 and int(row['home_mtz']>0) and int(row['tour_mode'])>0):
			avail=range(9*1092+1)
			size=0
			counter=counter+1
			print counter
			if (int(row['first_bound'])==1):
				origin=int(row['destination_mtz'])
			else:
				origin=int(row['origin_mtz'])
			home_zone=int(row['home_mtz'])
			tour_mode=int(row['tour_mode'])
			for item in original_title:
				fout.write('%s\t' % (row[item]))
			#attach shop(1092)
			for z in range(1,1093):
				shop=ZONE[z]['shop']
				fout.write('%s\t' % (shop))
			#attach employment(1092)
			for z in range(1,1093):
				employment=ZONE[z]['employment']
				fout.write('%s\t' % (employment))
			#attach population(1092)
			for z in range(1,1093):
				population=ZONE[z]['population']
				fout.write('%s\t' % (population))
			#attach area(1092)
			for z in range(1,1093):
				area=ZONE[z]['area']
				fout.write('%s\t' % (area))
			#attach central_dummy(1092)
			for z in range(1,1093):
				central_dummy=ZONE[z]['central_dummy']
				fout.write('%s\t' % (central_dummy))
			#attach cost_car_ERP_first+cost_car_ERP_second(1092)
			for z in range(1,1093):
				destination=int(ZONE[z]['zone_code'])
				if origin!=destination and destination!=home_zone and origin!=home_zone:
					cost_car_ERP=\
					(AM[(origin,destination)]['car_cost_erp']+PM[(origin,destination)]['car_cost_erp'])/2+\
					(AM[(destination,home_zone)]['car_cost_erp']+PM[(destination,home_zone)]['car_cost_erp'])/2-\
					(AM[(origin,home_zone)]['car_cost_erp']+PM[(origin,home_zone)]['car_cost_erp'])/2
				else:
					cost_car_ERP=0
				fout.write('%s\t' % (cost_car_ERP))
			#attach cost_car_OP_first+cost_car_OP_second(1092)
			for z in range(1,1093):
				destination=int(ZONE[z]['zone_code'])
				if origin!=destination and destination!=home_zone and origin!=home_zone:
					cost_car_OP=\
					(AM[(origin,destination)]['distance']*0.147+PM[(origin,destination)]['distance']*0.147)/2+\
					(AM[(destination,home_zone)]['distance']*0.147+PM[(destination,home_zone)]['distance']*0.147)/2-\
					(AM[(origin,home_zone)]['distance']*0.147+PM[(origin,home_zone)]['distance']*0.147)/2
				else:
					cost_car_OP=0
				fout.write('%s\t' % (cost_car_OP))
			#attach cost_car_parking(1092)
			for z in range(1,1093):
				parking_rate=ZONE[z]['parking_rate']
				duration=0
				cost_car_parking=(8*(duration>480)+duration*(duration<=480)/60.0)*parking_rate
				fout.write('%s\t' % (cost_car_parking))
			#attach cost_public_first+cost_public_second(1092)
			for z in range(1,1093):
				destination=int(ZONE[z]['zone_code'])
				if origin!=destination and destination!=home_zone and origin!=home_zone:
					cost_public=\
					(AM[(origin,destination)]['pub_cost']+PM[(origin,destination)]['pub_cost'])/2+\
					(AM[(destination,home_zone)]['pub_cost']+PM[(destination,home_zone)]['pub_cost'])/2-\
					(AM[(origin,home_zone)]['pub_cost']+PM[(origin,home_zone)]['pub_cost'])/2
				else:
					cost_public=0
				fout.write('%s\t' % (cost_public))
			#attach tt_car_ivt_first+tt_car_ivt_second(1092)
			for z in range(1,1093):
				destination=int(ZONE[z]['zone_code'])
				if origin!=destination and destination!=home_zone and origin!=home_zone:
					tt_car_ivt=\
					(AM[(origin,destination)]['car_ivt']+PM[(origin,destination)]['car_ivt'])/2+\
					(AM[(destination,home_zone)]['car_ivt']+PM[(destination,home_zone)]['car_ivt'])/2-\
					(AM[(origin,home_zone)]['car_ivt']+PM[(origin,home_zone)]['car_ivt'])/2

					if (tt_car_ivt>=0 or tt_car_ivt<0)==False:
						tt_car_ivt=\
						AM[(origin,destination)]['car_ivt']+AM[(destination,home_zone)]['car_ivt']-\
						AM[(origin,home_zone)]['car_ivt']
				else:
					tt_car_ivt=0
				fout.write('%s\t' % (tt_car_ivt))
			#attach tt_public_ivt_first+tt_public_ivt_second(1092)
			for z in range(1,1093):
				destination=int(ZONE[z]['zone_code'])
				if origin!=destination and destination!=home_zone and origin!=home_zone:
					tt_public_ivt=\
					(AM[(origin,destination)]['pub_ivt']+PM[(origin,destination)]['pub_ivt'])/2+\
					(AM[(destination,home_zone)]['pub_ivt']+PM[(destination,home_zone)]['pub_ivt'])/2-\
					(AM[(origin,home_zone)]['pub_ivt']+PM[(origin,home_zone)]['pub_ivt'])/2
				else:
					tt_public_ivt=0
				fout.write('%s\t' % (tt_public_ivt))
			#attach tt_public_out_first+tt_public_out_second(1092)
			for z in range(1,1093):
				destination=int(ZONE[z]['zone_code'])
				if origin!=destination and destination!=home_zone and origin!=home_zone:
					tt_public_out=\
					(AM[(origin,destination)]['pub_out']+PM[(origin,destination)]['pub_out'])/2+\
					(AM[(destination,home_zone)]['pub_out']+PM[(destination,home_zone)]['pub_out'])/2-\
					(AM[(origin,home_zone)]['pub_out']+PM[(origin,home_zone)]['pub_out'])/2
				else:
					tt_public_out=0
				fout.write('%s\t' % (tt_public_out))
			#attach walk_distance_first(1092)
			for z in range(1,1093):
				destination=int(ZONE[z]['zone_code'])
				if origin!=destination and destination!=home_zone and origin!=home_zone:
					walk_distance_first=AM[(origin,destination)]['distance']+AM[(destination,home_zone)]['distance']-AM[(origin,home_zone)]['distance']
				else:
					walk_distance_first=0
				fout.write('%s\t' % (walk_distance_first))
			#attach walk_distance_second(1092)
			for z in range(1,1093):
				destination=int(ZONE[z]['zone_code'])
				if origin!=destination and destination!=home_zone and origin!=home_zone:
					walk_distance_second=PM[(origin,destination)]['distance']+PM[(destination,home_zone)]['distance']-PM[(origin,home_zone)]['distance']
				else:
					walk_distance_second=0
				fout.write('%s\t' % (walk_distance_second))
			#attach availibility for 1092*9 columns
			#Public bus, MRT, Private bus, Drive1, Shared ride 2,Shared ride 3, Motor, Walk, Taxi
		
			#for Public bus, MRT,Private bus(1092*3)
			for z in range(1,1093):
				size=size+1
				destination=int(ZONE[z]['zone_code'])

				if origin==destination:
					avail[size]=0
				else:
					if AM[(origin,destination)]['pub_ivt']>0 and PM[(destination,origin)]['pub_ivt']>0:
						avail[size]=1
					else:
						avail[size]=0
				if 1 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			for z in range(1,1093):
				size=size+1
				destination=int(ZONE[z]['zone_code'])
				if origin==destination:
					avail[size]=0
				else:
					if AM[(origin,destination)]['pub_ivt']>0 and PM[(destination,origin)]['pub_ivt']>0:
						avail[size]=1
					else:
						avail[size]=0
				if 2 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			for z in range(1,1093):
				size=size+1
				destination=int(ZONE[z]['zone_code'])
				if origin==destination:
					avail[size]=0
				else:
					if (AM[(origin,destination)]['pub_ivt']>0 and PM[(destination,origin)]['pub_ivt']>0):
						avail[size]=1
					else:
						avail[size]=0
				if 3 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			#for drive1 (1092)
			for z in range(1,1093):
				size=size+1
				if int(row['driver_avail'])==1:
					avail[size]=1
				else:
					avail[size]=0
				if 4 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			#for share2 (1092)
			for z in range(1,1093):
				size=size+1
				#if int(row['car_passenger_avail_dummy'])==1:
				#	avail[size]=1
				#else:
				avail[size]=1
				if 5 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			#for share3 (1092)
			for z in range(1,1093):
				size=size+1
				#if int(row['car_passenger_avail_dummy'])==1:
				#	avail[size]=1
				#else:
				avail[size]=1
				if 6 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			#for motor(1092)
			for z in range(1,1093):
				size=size+1
				#if int(row['motor_avail_dummy'])==1:
				#avail[size]=1
				#else:
				avail[size]=1
				if 7 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			#for walk(1092)
			for z in range(1,1093):
				size=size+1
				destination=int(ZONE[z]['zone_code'])
				if origin==destination:
					avail[size]=0
				else:
					if (AM[(origin,destination)]['distance']<=5 and PM[(destination,origin)]['distance']<=5):
						avail[size]=1
					else:
						avail[size]=0
				if 8 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			#for taxi(1092)
			for z in range(1,1093):
				size=size+1
				avail[size]=1
				if 9 not in tour_trip_avail[tour_mode]:
					avail[size]=0
				fout.write('%s\t' % (avail[size]))
			
			combined_choice=int(row['combine_choice'])
			if combined_choice==0:
				fout.write('%s' % 1)
			else:
				if avail[combined_choice]==0:
					fout.write('%s' % 1)
					print [combined_choice,avail[combined_choice],1]
				else:
					fout.write('%s' % 0)
					print [combined_choice,avail[combined_choice],0]
			fout.write('\n')
		
