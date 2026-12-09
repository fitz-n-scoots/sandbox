hull(){
translate([0,2,7.5])
cylinder(r = 3,$fn = 100,h =2);
translate([0,-2,7.5])
cylinder(r = 3,$fn = 100,h =2);
}

hull(){
cylinder(r = 3,$fn = 100,h =5.25);
translate([0,4.75,0])
cylinder(r = 3,$fn = 100,h =5.25);
}

translate([0,0,5])
cylinder(r = 3,$fn = 100,h =2.5);

translate([7.5,-1,2.625])
cube([15,4,5.25],center = true);

hull(){
translate([15,0,0])
cylinder(r = 3,$fn = 100,h =5.25);


translate([15,2.5,0])
cylinder(r = 3,$fn = 100,h =5.25);
}