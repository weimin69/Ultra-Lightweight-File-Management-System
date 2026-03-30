import argparse
from file_manager.organizer import organize_files
from file_manager.finder import find_files
from file_manager.deleter import delete_file
from file_manager.stats import show_stats

def main():
    parser = argparse.ArgumentParser(description="文件管理工具")

    subparsers = parser.add_subparsers(dest="command")

    # organize
    parser_organize = subparsers.add_parser("organize")
    parser_organize.add_argument("path")

    # find
    parser_find = subparsers.add_parser("find")
    parser_find.add_argument("path")
    parser_find.add_argument("keyword")

    # delete
    parser_delete = subparsers.add_parser("delete")
    parser_delete.add_argument("path")
    parser_delete.add_argument("filename")

    # stats
    parser_stats = subparsers.add_parser("stats")
    parser_stats.add_argument("path")

    args = parser.parse_args()

    if args.command == "organize":
        organize_files(args.path)
    elif args.command == "find":
        find_files(args.path, args.keyword)
    elif args.command == "delete":
        delete_file(args.path, args.filename)
    elif args.command == "stats":
        show_stats(args.path)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()