package main

import (
	"flag"
	"fmt"
	"os"
	"path/filepath"
	"strings"
)

func category(name string) string {
	ext := strings.ToLower(filepath.Ext(name))
	switch ext {
	case ".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp": return "Images"
	case ".mp4", ".mkv", ".mov", ".avi", ".webm": return "Videos"
	case ".mp3", ".wav", ".flac", ".ogg", ".m4a": return "Audio"
	case ".pdf", ".doc", ".docx", ".txt", ".md", ".xls", ".xlsx", ".ppt", ".pptx": return "Documents"
	case ".zip", ".rar", ".7z", ".tar", ".gz": return "Archives"
	case ".exe", ".msi", ".apk", ".dmg": return "Installers"
	default: return "Other"
	}
}
func uniqueDestination(dir, name string) string {
	ext := filepath.Ext(name); base := strings.TrimSuffix(name, ext)
	for i := 1; ; i++ { candidate := filepath.Join(dir, name); if i > 1 { candidate = filepath.Join(dir, fmt.Sprintf("%s (%d)%s", base, i, ext)) }; if _, err := os.Lstat(candidate); os.IsNotExist(err) { return candidate } }
}
func organize(root string, apply bool) error {
	entries, err := os.ReadDir(root); if err != nil { return err }
	for _, entry := range entries {
		if entry.IsDir() || strings.HasPrefix(entry.Name(), ".") { continue }
		source := filepath.Join(root, entry.Name()); destDir := filepath.Join(root, category(entry.Name()))
		dest := uniqueDestination(destDir, entry.Name())
		if apply { if err := os.MkdirAll(destDir, 0755); err != nil { return err }; if err := os.Rename(source, dest); err != nil { return fmt.Errorf("move %s: %w", entry.Name(), err) }; fmt.Printf("MOVED  %s -> %s\n", entry.Name(), filepath.Base(destDir))
		} else { fmt.Printf("WOULD MOVE  %s -> %s\n", entry.Name(), filepath.Base(destDir)) }
	}
	return nil
}
func main() {
	dir := flag.String("dir", ".", "folder to organize"); apply := flag.Bool("apply", false, "perform moves (default is dry-run)"); flag.Parse()
	root, err := filepath.Abs(*dir); if err != nil { fmt.Fprintln(os.Stderr, err); os.Exit(1) }
	info, err := os.Stat(root); if err != nil || !info.IsDir() { fmt.Fprintln(os.Stderr, "directory does not exist:", root); os.Exit(1) }
	if *apply { fmt.Println("Applying organization in", root) } else { fmt.Println("DRY RUN in", root, "(use -apply to move files)") }
	if err := organize(root, *apply); err != nil { fmt.Fprintln(os.Stderr, err); os.Exit(1) }
}
