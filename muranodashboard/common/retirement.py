#    Licensed under the Apache License, Version 2.0 (the "License"); you may
#    not use this file except in compliance with the License. You may obtain
#    a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
#    WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
#    License for the specific language governing permissions and limitations
#    under the License.

"""Application Catalog retirement: deployment freeze and user notice.

New deployments follow the murano create_environment policy rule, so
setting it to admin_api in the dashboard's murano policy file (as on the
API) freezes them for everyone else. MURANO_RETIREMENT_NOTICE, a dict
with 'message' and optional 'url', is shown on the Applications pages.
"""

from django.conf import settings
from django.utils.translation import gettext_lazy as _
from openstack_dashboard import policy

CREATE_RULE = (("murano", "create_environment"),)

FROZEN_MESSAGE = _("New applications can no longer be deployed: the "
                   "Application Catalog service is being retired. Existing "
                   "environments can still be viewed and deleted.")


def deploy_allowed(request):
    return policy.check(CREATE_RULE, request)


def notice():
    return getattr(settings, 'MURANO_RETIREMENT_NOTICE', None)


def context(request):
    return {'deploy_allowed': deploy_allowed(request),
            'retirement_notice': notice()}
