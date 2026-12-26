use strict;
use warnings;
my ($start,$target)=@ARGV;
my %trail=($start => '');
my @todo=($start);
while (@todo) {
    my $p=shift @todo;
    my $file= $p =~ s!\.!/!gr;
    open my $fh, '<', "$file.lean" or die "$p $!" if -f "$file.lean";
    next unless -f "$file.lean";
    my $n=0;
    while (<$fh>){
      ++$n;
      if (/\b$target\b/ && !/^\s*(--|import)/) {
        my @path=("$p $n");
        my $q=$p;
        while ($q ne $start){$q=$trail{$q};unshift @path, $q}
        print(join(" -> ", @path),"\n");
        last;
      }
      next unless /^\s*(?:public\s+)?import\s+((?:YM|YangMills|Comparators)\.[A-Za-z0-9_.]+)/;
      my $r=$1;
      next if exists $trail{$r};
      $trail{$r}=$p;
      push @todo,$r;
    }
    close $fh or die "$p $!";
}
