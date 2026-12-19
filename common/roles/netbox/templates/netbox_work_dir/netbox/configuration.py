ALLOWED_HOSTS = {{ netbox_allowed_hosts | default(['*']) | to_nice_json }}
DATABASE = {
    'ENGINE': 'django.db.backends.postgresql',
    'NAME': '{{ netbox_db_name | default("netbox") }}',
    'USER': '{{ netbox_db_user | default("netbox") }}',
    'PASSWORD': '{{ netbox_db_password }}',
    'HOST': '{{ netbox_db_host | default("localhost") }}',
    'PORT': '{{ netbox_db_port | default("") }}',
    'CONN_MAX_AGE': {{ netbox_db_conn_max_age | default(300) }},
}
REDIS = {
    'tasks': {
        'HOST': '{{ netbox_redis_host }}',
        'PORT': {{ netbox_redis_port }},
        'USERNAME': '{{ netbox_redis_user }}',
        'PASSWORD': '{{ netbox_redis_password }}',
        'DATABASE': 0,
        'SSL': {{ 'True' if netbox_redis_ssl else 'False' }},
    },
    'caching': {
        'HOST': '{{ netbox_redis_host }}',
        'PORT': {{ netbox_redis_port }},
        'USERNAME': '{{ netbox_redis_user }}',
        'PASSWORD': '{{ netbox_redis_password }}',
        'DATABASE': 1,
        'SSL': {{ 'True' if netbox_redis_ssl else 'False' }},
    }
}
SECRET_KEY = '{{ netbox_secret_key }}'

TIME_ZONE = '{{ netbox_time_zone | default("UTC") }}'
DATE_FORMAT = '{{ netbox_date_format | default("N j, Y") }}'
SHORT_DATE_FORMAT = '{{ netbox_short_date_format | default("Y-m-d") }}'
TIME_FORMAT = '{{ netbox_time_format | default("g:i a") }}'
SHORT_TIME_FORMAT = '{{ netbox_short_time_format | default("H:i:s") }}'
DATETIME_FORMAT = '{{ netbox_datetime_format | default("N j, Y g:i a") }}'
SHORT_DATETIME_FORMAT = '{{ netbox_short_datetime_format | default("Y-m-d H:i") }}'
{% if netbox_plugins is defined and netbox_plugins | length > 0 %}
PLUGINS = {{ netbox_plugins | to_nice_json }}
{% endif %}
{% if netbox_plugins_config is defined and netbox_plugins_config | length > 0 %}
PLUGINS_CONFIG = {{ netbox_plugins_config | to_nice_json }}
{% endif %}
{% if netbox_api_token_peppers is defined and netbox_api_token_peppers | length > 0 %}
API_TOKEN_PEPPERS = {
{% for pepper_id, pepper_value in netbox_api_token_peppers.items() %}
    {{ pepper_id | int }}: '{{ pepper_value }}',
{% endfor %}
}
{% endif %}
{% set trusted_https = netbox_allowed_hosts | reject('equalto', '*') | map('regex_replace', '^(.*)$', 'https://\\1') | list %}
{% set trusted_http = netbox_allowed_hosts | reject('equalto', '*') | map('regex_replace', '^(.*)$', 'http://\\1') | list %}
CSRF_TRUSTED_ORIGINS = {{ (trusted_https + trusted_http) | to_nice_json }}
