# LINKER: Link Shortener & Stats Tool

Python command-line tool for shortening URLs and retrieving click statistics using the VK (VKontakte) API. This script allows you to create short vk.cc links and track their performance over time.

### Features
* **URL Shortening**: Convert long URLs into short vk.cc links via VK's API

* **Click Analytics**: Retrieve total view counts for existing vk.cc links

* **Link Validation**: Automatically detect whether a given URL is already a shortened vk.cc link

* **Error Handling**: Comprehensive error handling for API responses and network issues

* **Environment Configuration**: Secure management of API credentials using environment variables

### How to install

Before installation, you need:
* Python 3.6 or higher
* A VK account with an access token
* VK API access (typically available to all registered users)

*To get a access token, follow the instructions on the official developer [page](https://dev.vk.com/ru/api/getting-started).* 

Ultimately, you should have the following token type: `e6cb6b75e6cb6b75e6cb6b759fe5f7d761ee6cbe6cb6b758fd9916322604433859d850e`

**Clone or download this repository:**

```bash
git clone <repository-url>
cd <repository-directory>
```
**Install required dependencies:**

```bash
pip install -r requirements.txt
```

### Configuration
1. Create a .env file in the project root directory
2. Add your VK API credentials:

```env
VK_TOKEN=`your_vk_access_token_here`
VK_API_VERSION=`5.131`
```

### Usage
```bash
python linker.py <your link>
```

### Project Goals

This code was written for educational purposes as part of an online course for web developers at [dvmn.org](https://dvmn.org/).