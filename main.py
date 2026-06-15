# -*- coding: utf-8 -*-

import json


# 로그 파일명과 JSON 저장 파일명 상수 관리
LOG_FILE = 'mission_computer_main.log'
JSON_FILE = 'mission_computer_main.json'


# 로그 파일 읽기 및 파일 처리 오류 예외 처리
def read_log_file(file_name):
    try:
        with open(file_name, 'r', encoding='utf-8') as file:
            return file.readlines()
    except FileNotFoundError:
        print(f'[Error] Cannot find {file_name}.')
    except PermissionError:
        print(f'[Error] Permission denied while reading {file_name}.')
    except UnicodeDecodeError:
        print(f'[Error] Cannot decode {file_name}.')
    except OSError as error:
        print(f'[Error] Failed to read {file_name}: {error}')

    return []


# 읽어들인 로그 파일의 전체 내용 출력
def print_log_file(lines):
    print('=== mission_computer_main.log ===')

    for line in lines:
        print(line.rstrip())


# 로그 내용을 콤마 기준으로 분리하여 리스트 객체로 변환
def convert_lines_to_list(lines):
    log_list = []

    for line in lines[1:]:
        # 메시지 안에 콤마가 있어도 앞의 두 구분자만 기준으로 분리
        parts = line.strip().split(',', 2)

        if len(parts) != 3:
            continue

        timestamp, event, message = parts
        log_list.append([timestamp, event, message])

    return log_list


# 변환된 리스트 객체 출력
def print_log_list(log_list):
    print('\n=== List object ===')
    print(log_list)


# 리스트 객체를 시간의 역순으로 정렬
def sort_log_list_by_time_desc(log_list):
    log_list.sort(key=lambda log: log[0], reverse=True)
    return log_list


# 리스트 객체를 날짜 및 시간을 키로 사용하는 사전 객체로 변환
def convert_list_to_dict(log_list):
    log_dict = {}

    for timestamp, event, message in log_list:
        log_dict[timestamp] = {
            'event': event,
            'message': message
        }

    return log_dict


# 사전 객체를 JSON 포맷으로 파일에 저장하고 오류 예외 처리
def save_dict_to_json(log_dict, file_name):
    try:
        with open(file_name, 'w', encoding='utf-8') as file:
            json.dump(log_dict, file, ensure_ascii=False, indent=4)
    except PermissionError:
        print(f'[Error] Permission denied while writing {file_name}.')
        return False
    except OSError as error:
        print(f'[Error] Failed to write {file_name}: {error}')
        return False

    return True


# 사전 객체에서 입력한 문자열이 포함된 로그 검색
def search_logs(log_dict, keyword):
    found_logs = {}
    lower_keyword = keyword.lower()

    for timestamp, log in log_dict.items():
        event = log['event']
        message = log['message']
        target = f'{timestamp},{event},{message}'.lower()

        if lower_keyword in target:
            found_logs[timestamp] = log

    return found_logs


# 검색 결과 출력
def print_search_result(found_logs):
    print('\n=== Search result ===')

    if not found_logs:
        print('No logs found.')
        return

    for timestamp, log in found_logs.items():
        print(f'{timestamp},{log["event"]},{log["message"]}')


# 사용자에게 검색할 문자열을 입력받아 보너스 검색 기능 실행
def run_search(log_dict):
    try:
        keyword = input('\nSearch keyword (Enter to skip): ').strip()
    except EOFError:
        return

    if keyword:
        found_logs = search_logs(log_dict, keyword)
        print_search_result(found_logs)


# 전체 로그 분석 과정을 순서대로 실행
def main():
    lines = read_log_file(LOG_FILE)

    if not lines:
        return

    print_log_file(lines)

    log_list = convert_lines_to_list(lines)
    print_log_list(log_list)

    sorted_log_list = sort_log_list_by_time_desc(log_list)
    log_dict = convert_list_to_dict(sorted_log_list)

    if save_dict_to_json(log_dict, JSON_FILE):
        print(f'\nSaved {JSON_FILE}.')

    run_search(log_dict)


if __name__ == '__main__':
    main()
