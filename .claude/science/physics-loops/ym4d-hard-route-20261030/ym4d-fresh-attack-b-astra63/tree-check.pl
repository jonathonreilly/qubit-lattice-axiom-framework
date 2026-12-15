use strict;
use warnings;
use Digest::SHA qw(sha1_hex);
my $dir = shift @ARGV;
my $n = 0;
while (<>) {
  chomp;
  my ($path,$sha) = split /\t/;
  die "Invalid path $path" unless $path =~ m{^lean/(?:\w+/)*\w+\.lean$};
  open my $fh, "<:raw", "$dir/$path" or die "$path $!";
  my $src = do {local $/; <$fh>};
  close $fh or die $!;
  my $digest = sha1_hex("blob ".length($src)."\0".$src);
  die "Blob mismatch $path" unless $digest eq $sha;
  $n++;
  print "$path\t$digest\n";
}
warn "verified $n files\n";
