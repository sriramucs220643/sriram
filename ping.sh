#!/bin/bash

echo "enter ip:"
read ip

ping -c 4 $ip
