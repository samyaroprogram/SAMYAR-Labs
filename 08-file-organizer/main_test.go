package main

import (
	"os"
	"path/filepath"
	"testing"
)
func TestCategory(t *testing.T) { if category("photo.PNG") != "Images" || category("notes.xyz") != "Other" { t.Fatal("extension classification failed") } }
func TestUniqueDestination(t *testing.T) { d:=t.TempDir(); os.WriteFile(filepath.Join(d,"report.txt"),[]byte("old"),0600); if got:=filepath.Base(uniqueDestination(d,"report.txt"));got!="report (2).txt"{t.Fatalf("got %s",got)} }
func TestDryRunDoesNotMove(t *testing.T) { d:=t.TempDir(); file:=filepath.Join(d,"image.png");os.WriteFile(file,[]byte("x"),0600);if err:=organize(d,false);err!=nil{t.Fatal(err)};if _,err:=os.Stat(file);err!=nil{t.Fatal("dry run changed source")} }
