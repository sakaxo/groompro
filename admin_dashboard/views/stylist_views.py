from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from barber_dashboard.models import StylistProfile
from django.views.decorators.http import require_POST
from django.db.models import Q


def stylists(request):
    return render(request, 'admin_dashboard/pages/people/stylist/list_stylists.html')


def get_stylists(request):
    search = request.GET.get('search', None)

    stylists = StylistProfile.objects.select_related('user', 'branch').all()

    if search:
        stylists = stylists.filter(
            Q(user__first_name__icontains=search) |
            Q(user__last_name__icontains=search) |
            Q(user__email__icontains=search) |
            Q(user__phone_number__icontains=search) |
            Q(branch__name__icontains=search) 
        )

    data = [
        {
            'id': stylist.id,
            'name': stylist.get_full_name(),
            'email': stylist.user.email,
            'phone': stylist.user.phone_number,
            'branch': stylist.branch.name if stylist.branch else None,  # Handle null branch
            'status': stylist.status
        }
        for stylist in stylists
    ]
    return JsonResponse({'stylists': data}, safe=False)


def get_branch_stylists(request, branch_id):
    pass


def add_stylist(request):
    pass

def stylist_profile(request, stylist_id):
    # Use select_related to optimize related data fetching
    stylist = get_object_or_404(
        StylistProfile.objects.select_related('user', 'branch'),
        id=stylist_id
    )
    return render(request, 'admin_dashboard/pages/people/stylist/stylist_profile.html', {'stylist': stylist})

@require_POST
def delete_stylist(request):
    try:
        stylist_id = request.POST.get('record_id')
        stylist = get_object_or_404(StylistProfile, id=stylist_id)
        stylist.delete()
    
    except StylistProfile.DoesNotExist:
        return JsonResponse({'success': False,'message': 'Stylist not found.'}, status=404)
    
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'success': True, 'message': 'Stylist deleted successfully.'})