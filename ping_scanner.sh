#!/bin/bash

read -p "Enter ip :" ip

ping -c 4 $ip
