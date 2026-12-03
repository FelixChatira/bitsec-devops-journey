#!/bin/bash

if [ "$#" -lt 2 ]
then
	echo "Number of arguments is less than 2"
	exit 1
else 
	for item in "$@"; do
	echo "$item"
done
fi
echo "$0"
echo "$@"
