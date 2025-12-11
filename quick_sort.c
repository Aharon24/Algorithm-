#include <stdio.h>


void  print_arr(int *arr,int len)
{
    int i;

    i = 0;
    while (i < len)
    {
        printf("%d ", arr[i]);
        i++;
    }
    printf("\n");
}
void swap(int *a, int *b)
{
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

void q_sort(int *arr, int len)
{
    int i;
    int j;
    int pivot;

    i = 0;
    j = 0;
    pivot = len - 1;
    if (len <= 1)
        return ;
    printf("p and Start  -> %d\n",pivot);
    while (j < pivot)
    {
        if (arr[j] <= arr[pivot])
        {
            swap(&arr[i],&arr[j]);
            i++;
        }
        j++;
    }
    swap(&arr[i],&arr[pivot]);
    q_sort(arr, i);
    q_sort(arr + i + 1, len - i - 1);
}

int main(void)
{
    int arr[] = {6, 5, 1, 2, 3, 8, 4, 7, 9, 2};

    printf("start\n");
    print_arr(arr,10);
    q_sort(arr ,10); 
    print_arr(arr,10);
}