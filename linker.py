from urllib.parse import urlparse
import requests
from dotenv import load_dotenv
import os
import argparse


def shorten_link(token, api_version, url):
    params = {
        'access_token': token,
        'v': api_version,
        'url': url
    }
    method_url = 'https://api.vk.com/method/utils.getShortLink'
    response = requests.get(method_url, params=params)
    response.raise_for_status()
    response_data = response.json()

    if 'error' in response_data:
        error_msg = response_data.get('error').get('error_msg')
        raise Exception(error_msg)
    else:
        return response_data.get('response').get('short_url')


def count_clicks(token, api_version, short_link):
    params = {
        'access_token': token,
        'v': api_version,
        'key': urlparse(short_link).path[1:],
        'interval': 'forever'
    }
    method_url = 'https://api.vk.com/method/utils.getLinkStats'
    response = requests.get(method_url, params=params)
    response.raise_for_status()
    response_data = response.json()

    if 'error' in response_data:
        error_msg = response_data.get('error').get('error_msg')
        raise Exception(error_msg)
    else:
        stats = response_data.get('response').get('stats')
        if stats and len(stats) > 0:
            return stats[0].get('views')
        else:
            return 0


def is_short_link(url, token, api_version):
    domain = 'vk.cc'

    if domain not in url:
        return False
    params = {
        'access_token': token,
        'v': api_version,
        'url': url
    }
    method_url = 'https://api.vk.com/method/utils.checkLink'
    response = requests.get(method_url, params=params)
    response.raise_for_status()
    response_data = response.json()

    if 'error' in response_data:
        return False

    return 'link' in response_data.get('response', {})


def main():
    load_dotenv()
    token = os.environ['VK_TOKEN']
    api_version = os.environ['VK_API_VERSION']
    parser = argparse.ArgumentParser(description="-= Program to reduce your links =-")
    parser.add_argument('url', help='Your link for interaction', type=str)
    args = parser.parse_args()
    url = args.url

    try:
        if is_short_link(url, token, api_version):
            print(f'Number of clicks: {count_clicks(token, api_version, url)}')
        else:
            print(f'{shorten_link(token, api_version, url)}')
    except requests.exceptions.HTTPError as e:
        print(f'HTTPError: {e}')
    except Exception as e:
        print(f'Error: {e}')


if __name__ == '__main__':
    main()
