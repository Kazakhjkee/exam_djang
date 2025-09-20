"""Views for the bulletin board app."""
from typing import Any, Dict
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.contrib.auth import login
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Advertisement, Comment
from .forms import AdvertisementForm, CommentForm, RegisterForm


class AdListView(LoginRequiredMixin, ListView):
    """Show paginated list of advertisements to authenticated users only."""
    model = Advertisement
    template_name = 'ads/ad_list.html'
    context_object_name = 'ads'
    paginate_by = 5


class AdDetailView(LoginRequiredMixin, DetailView):
    """Show a single advertisement with its comments."""
    model = Advertisement
    template_name = 'ads/ad_detail.html'
    context_object_name = 'ad'

    def get_context_data(self, **kwargs: Any) -> Dict[str, Any]:
        """Provide comment form and comments in context."""
        ctx = super().get_context_data(**kwargs)
        ctx['comment_form'] = CommentForm()
        return ctx


class IsAuthorMixin(UserPassesTestMixin):
    """Mixin ensuring only the ad owner can edit/delete."""
    def test_func(self) -> bool:
        obj = self.get_object()
        return obj.author == self.request.user


class AdCreateView(LoginRequiredMixin, CreateView):
    """Create a new advertisement."""
    model = Advertisement
    form_class = AdvertisementForm
    template_name = 'ads/ad_form.html'

    def form_valid(self, form: AdvertisementForm) -> HttpResponse:
        """Attach current user as author and save."""
        ad = form.save(commit=False)
        ad.author = self.request.user
        ad.save()
        messages.success(self.request, 'Объявление создано.')
        return redirect('ads:detail', pk=ad.pk)


class AdUpdateView(LoginRequiredMixin, IsAuthorMixin, UpdateView):
    """Edit an existing advertisement by its author."""
    model = Advertisement
    form_class = AdvertisementForm
    template_name = 'ads/ad_form.html'

    def form_valid(self, form: AdvertisementForm) -> HttpResponse:
        """Save changes and redirect to detail page."""
        ad = form.save()
        messages.success(self.request, 'Объявление обновлено.')
        return redirect('ads:detail', pk=ad.pk)


class AdDeleteView(LoginRequiredMixin, IsAuthorMixin, DeleteView):
    """Delete an advertisement if you are the author."""
    model = Advertisement
    success_url = reverse_lazy('ads:list')
    template_name = 'ads/ad_confirm_delete.html'

    def delete(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        """Provide success message then proceed with delete."""
        messages.success(self.request, 'Объявление удалено.')
        return super().delete(request, *args, **kwargs)


@login_required
def add_comment(request: HttpRequest, pk: int) -> HttpResponse:
    """Create a comment for an advertisement."""
    ad = get_object_or_404(Advertisement, pk=pk)
    form = CommentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        comment = form.save(commit=False)
        comment.ad = ad
        comment.author = request.user
        comment.save()
        messages.success(request, 'Комментарий добавлен.')
    return redirect('ads:detail', pk=pk)


class IsCommentAuthorMixin(UserPassesTestMixin):
    """Allow comment deletion only by comment author or ad author."""
    def test_func(self) -> bool:
        comment = self.get_object()
        return (comment.author == self.request.user) or (comment.ad.author == self.request.user)


class CommentDeleteView(LoginRequiredMixin, IsCommentAuthorMixin, DeleteView):
    """Delete a comment."""
    model = Comment
    template_name = 'ads/comment_confirm_delete.html'

    def get_success_url(self) -> str:
        """Return URL of related advertisement after deletion."""
        messages.success(self.request, 'Комментарий удален.')
        return reverse('ads:detail', kwargs={{'pk': self.object.ad.pk}})


def register(request: HttpRequest) -> HttpResponse:
    """Register a new user and log them in."""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация успешна. Добро пожаловать!')
            return redirect('ads:list')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {{'form': form}})
