from site_setup.models import SiteSetupModel
from catalog.models import CategoryModel
import random

def layout_variable(request):
    site_info = SiteSetupModel.objects.first()
    category_list = CategoryModel.objects.all()
    title_list = ["Vitafoam Shop Abuja", "Vitafoam Office Abuja", "Vitafoam Depot Abuja", "Vitafoam Store Abuja", "Vitafoam Online Store", "Vitafoam Mattress", "Vitafoam Pillows"]
    site_title = random.choice(title_list)
    return {'site_info': site_info,
            'five_cate_list': category_list[:5],
            'full_cate_list': category_list,
	    'site_title': site_title
        }



