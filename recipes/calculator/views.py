

# Create your views here.


from django.shortcuts import render
from django.http import HttpResponseNotFound

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },

}


def recipe_view(request, dish):
    recipe = DATA.get(dish)

    if recipe is None:
        return HttpResponseNotFound(f"Рецепт для '{dish}' не найден.")

    adjusted_recipe = recipe.copy()

    servings = request.GET.get('servings')
    if servings:
        try:
            servings = int(servings)
            if servings > 0:
                for ingredient in adjusted_recipe:
                    adjusted_recipe[ingredient] *= servings
        except ValueError:
            pass

    context = {
        'recipe': adjusted_recipe
    }
    return render(request, 'calculator/index.html', context)