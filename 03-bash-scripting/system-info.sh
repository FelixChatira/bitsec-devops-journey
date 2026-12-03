#!/bin/bash

day=$(date);
current_user=$(whoami);
dir=$(pwd);
host=$(hostname)
git_author=$(git config --global user.name)
branch=$(git branch --show-current)
inside=$(git rev-parse --is-inside-work-tree)
echo "=====START OF SYSTEM-INFO======"
echo
echo "Welcome, you are logged in as $current_user"
echo "==============================="
echo
echo "Today's date is $day"
echo "==============================="
echo
echo "You are currently in the $dir directory"
echo "==============================="
echo 
echo "The HOSTNAME of the machine is $host"
echo "==============================="
echo
if $inside 2>/dev/null
then 
	echo "You are INSIDE the $branch and the author is $git_author"
else
	echo "You are NOT INSIDE a Git repository"
fi
echo
echo "=========END OF FILE============="
