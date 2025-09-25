#!/usr/bin/python
from subprocess import call
# Create an array of buffers, starting with only one "A"
buffer=["A"]
increment=100 #Increment each new buffer we sent with 100 "A"s
counter=100 # Just a counter to keep track
while len(buffer) <= 20:
    buffer.append("A"*counter)
    counter+=increment
# For each buffer we have in our array, call the applicatiion and send the buffer
for string in buffer:
    print("\nFuzzing with %s bytes" % len(string))
    # print "String = %s" % string
    call('./fuzzme ' + string, shell=True)
